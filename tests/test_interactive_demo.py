"""Keep the browser calculator in sync with the public synthetic fund disclosures."""

import csv
import json
import shutil
import subprocess
from datetime import date
from pathlib import Path

import pytest

from portfolio_lab.demo import create_demo
from portfolio_lab.evidence import read_json
from portfolio_lab.exposure import aggregate_exposure, build_exposure
from portfolio_lab.models import Holding


@pytest.fixture(scope="module")
def scenarios(tmp_path_factory):
    root = create_demo(tmp_path_factory.mktemp("interactive") / "demo")
    holdings = [Holding.model_validate(row) for row in read_json(root / "private/holdings.json")]
    with (root / "positions.csv").open(encoding="utf8", newline="") as handle:
        amounts = {row["code"]: float(row["market_value"]) for row in csv.DictReader(handle)}
    weights = {code: amount / sum(amounts.values()) for code, amount in amounts.items()}
    as_of = date.fromisoformat(read_json(root / "config/research.json")["as_of"])
    matrix, _, _, _, registry, _ = build_exposure(list(weights), holdings, as_of)
    stock = "US:SYNTH_A"
    results = []
    for feeder in range(41):
        weights.update({"990003": (40 - feeder) / 100, "990004": feeder / 100})
        exposure = aggregate_exposure(matrix, weights, registry)
        traced = 100 * exposure["security_exposure"][stock]
        known = 100 * exposure["resolved_nav_fraction"]
        direct = 100 * sum(weights[h.fund] * h.weight for h in holdings if h.security == stock)
        results.append(
            dict(
                direct=direct,
                indirect=traced - direct,
                stock=traced,
                other=known - traced,
                unknown=100 - known,
                defensive=40 - feeder,
            )
        )
    return results


def test_published_default_breakdown(scenarios):
    assert scenarios[15] == pytest.approx(
        dict(direct=25.75, indirect=5.40, stock=31.15, other=40.75, unknown=28.10, defensive=25)
    )


def test_browser_slider_matches_look_through(scenarios):
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js is required to run the browser calculator")
    script = """
        const assert = require("node:assert/strict");
        const { calculate } = require("./docs/exposure.js");
        for (const value of [-1, 41, 1.5, NaN, Infinity, "15", null, undefined, true]) {
            assert.throws(() => calculate(value), RangeError);
        }
        console.log(JSON.stringify(Array.from({length: 41}, (_, i) => calculate(i))));
    """
    output = subprocess.check_output(
        [node, "-e", script], cwd=Path(__file__).resolve().parents[1], text=True, timeout=15
    )
    for feeder, actual in enumerate(json.loads(output)):
        assert actual == pytest.approx(scenarios[feeder], abs=1e-9), f"Feeder weight {feeder}%"
