# Portfolio Evidence Lab

[![Quality](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/actions/workflows/ci.yml/badge.svg)](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/actions/workflows/ci.yml)
[![Python 3.12 and 3.13](https://img.shields.io/badge/Python-3.12%20%7C%203.13-blue)](pyproject.toml)
[![MIT license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Release](https://img.shields.io/github/v/release/moonmu687-wq/portfolio-evidence-lab-oss)](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest)

Trace a stock through nested funds, measure its share of the portfolio and see what remains undisclosed. The Python toolkit also estimates portfolio risk and saves the inputs and code needed to reproduce each run.

**[Try the interactive demo](https://moonmu687-wq.github.io/portfolio-evidence-lab-oss/?lang=en)** · [中文说明](README.zh-CN.md) · [HTML report](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest/download/Portfolio_Decision_Report.html) · [Report with CSV and JSON](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest/download/synthetic-demo.zip)

## Four funds, one stock

How much of this synthetic portfolio can we trace to stock X (`US:SYNTH_A`)? Funds A and B account for **25.75%**. The feeder fund D invests 80% of its assets in A, adding **5.40 percentage points** through a third path.

| Path to stock X | Calculation | Share of portfolio NAV |
| --- | ---: | ---: |
| A → X | 35% × 45% | 15.75% |
| B → X | 25% × 40% | 10.00% |
| D → A → X | 15% × 80% × 45% | 5.40% |
| **Identified exposure to X** | | **31.15%** |

Other identified assets account for 40.75%. The remaining **28.10%** is unknown. The disclosures establish 31.15% as a lower bound on exposure to X in this long-only example.

[Move D from 15% to 0%](https://moonmu687-wq.github.io/portfolio-evidence-lab-oss/?lang=en) and watch the third path disappear. Each percentage point you take from D goes to defensive fund C. A and B stay fixed. The slider covers 0–40%. All funds, holdings, prices and amounts are fictional.

[Inspect the inputs](src/portfolio_lab/demo.py) · [Follow the calculation](src/portfolio_lab/exposure.py) · [Check the default results](tests/test_demo.py) · [Test all 41 scenarios](tests/test_interactive_demo.py)

<details>
<summary>See the generated report and risk contributions</summary>

![Synthetic report showing known and unknown holdings](docs/demo/report-overview.png)

Fund A (990001) accounts for 35% of capital and contributes about 49% of estimated portfolio volatility in the baseline example.

![Capital weights and contributions to volatility in the synthetic portfolio](docs/demo/report-weights.png)

Open the standalone HTML in a browser without installing Python. Extract the [full bundle](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest/download/synthetic-demo.zip) to follow the report's CSV and JSON links. [Preview details](docs/demo/README.md)

</details>

## Try it offline

For the interactive example alone, open `docs/index.html` from a local checkout. For the full report, use the Python package.

Start in an active Python 3.12 or 3.13 virtual environment. Skip the first two commands if you are already in the repository root.

```sh
git clone https://github.com/moonmu687-wq/portfolio-evidence-lab-oss.git
cd portfolio-evidence-lab-oss
python -m pip install -c requirements.lock .
portfolio-lab demo --destination demo-workspace
```

Open the HTML file at the path printed by the command. Installation fetches dependencies. The demo then runs offline without credentials. Choose a fresh destination for each run.

## Verify and replay

Replace `RUN_ID` with the directory name between `runs/` and `Portfolio_Decision_Report.html` in the printed path. Use the workspace generated above. The downloadable report bundle contains outputs only.

```sh
portfolio-lab verify demo-workspace/private/runs/RUN_ID/manifest.json --root demo-workspace
portfolio-lab replay demo-workspace/private/runs/RUN_ID/manifest.json --root demo-workspace --destination replay-workspace
```

Verification checks the saved input, code and output hashes. The accuracy of the underlying disclosures still needs independent review. Replay runs the saved code in a new directory and requires matching Python and package versions. Only replay workspaces you trust.

## Bring local data

Use a separate source checkout. Prepare `positions.csv`, CNY total-return NAVs, dated holdings and the research configuration as described in the [input guide](docs/DATA.md). Then run these commands from the checkout root.

```sh
portfolio-lab import-csv positions.csv --output private/ssot/raw.json
portfolio-lab run --root .
```

The engine checks dates and fund cycles, reconciles weights and bounds overlap when disclosures are incomplete. The report includes volatility contributions, drawdown, historical weekly CVaR and comparisons of constrained portfolios with costs and a chronological holdout. Treat the comparisons as research scenarios.

## Development

```sh
python -m pip install -c requirements.lock -e ".[dev]"
python -m pytest -q
python -m ruff check src tests scripts
python -m ruff format --check src tests scripts
python -m build
```

With Node.js available, pytest also checks the interactive calculator against the Python engine at every slider position. CI tests Python 3.12 and 3.13 on Linux and Windows, including installation from a built wheel, verification and replay. AI tools assisted with code and documentation. Please share [reproducible examples](CONTRIBUTING.md) using synthetic data.

## Download a version

[GitHub Releases](https://github.com/moonmu687-wq/portfolio-evidence-lab-oss/releases/latest) include the wheel, source archive, synthetic reports and SHA-256 checksums. To install a downloaded wheel, run `python -m pip install PATH_TO_WHEEL` with the actual file path, then run the demo command above.

[Changelog](CHANGELOG.md) · [Maintenance](docs/MAINTENANCE.md) · [MIT license](LICENSE)

## Privacy and data

Keep private workspaces, reports and credentials out of Git and public issues. The public demo and release process use synthetic inputs. Data providers set their own access and redistribution terms. See the [source register](docs/DATA_SOURCES.md) before using an adapter.

## Related projects

[QuantStats](https://github.com/ranaroussi/quantstats) for performance analytics · [Riskfolio-Lib](https://github.com/dcajasn/Riskfolio-Lib) for optimization · [fund-overlap-lab](https://github.com/JordiCorbilla/fund-overlap-lab) for fund overlap
