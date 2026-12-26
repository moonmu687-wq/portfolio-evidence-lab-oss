"use strict";

const $ = id => document.getElementById(id);
const pct = n => n.toFixed(2) + "%";
const weight = $("weight");
const presets = document.querySelectorAll("[data-weight]");
const params = new URLSearchParams(location.search);
const lang = params.get("lang");
let zh = lang === "zh" || (lang !== "en" && navigator.language.startsWith("zh"));
const labels = Array.from(document.querySelectorAll("[data-zh]"), el => [el, el.textContent]);

function showWeight() {
  const d = Number(weight.value);
  const s = window.PortfolioExample.calculate(d);
  const result = pct(s.stock);
  const text = {
    total: result, stock: result, sum: result,
    via: pct(s.indirect), third: pct(s.indirect),
    other: pct(s.other), unknown: pct(s.unknown),
    c: s.defensive + "%", d: d + "%", d2: d + "%", value: d + "%",
    formula: "35% × 30% + 25% × 40% + " + s.defensive + "% × 10% + " +
      d + "% × 34% = " + pct(s.unknown),
    summary: zh ? "股票 X 的已识别敞口 " + result + "，未识别资产 " + pct(s.unknown)
                : "Identified exposure to X " + result + ", unidentified assets " + pct(s.unknown)
  };
  for (const [id, content] of Object.entries(text)) $(id).textContent = content;
  $("partX").style.width = result;
  $("partOther").style.width = pct(s.other);
  $("partUnknown").style.width = pct(s.unknown);
  weight.style.setProperty("--fill", (d * 2.5) + "%");
  weight.setAttribute("aria-valuetext", d + "%");
  for (const button of presets) {
    button.setAttribute("aria-pressed", String(Number(button.dataset.weight) === d));
  }
}

function localize() {
  document.documentElement.lang = zh ? "zh-CN" : "en";
  document.title = (zh ? "四只基金，一只股票" : "Four funds, one stock") + " · Portfolio Evidence Lab";
  for (const [el, en] of labels) el.textContent = zh ? el.dataset.zh : en;
  $("language").lang = zh ? "en" : "zh-CN";
  $("language").textContent = zh ? "English" : "中文";
  $("language").hidden = false;
  showWeight();
}

function setWeight(n) {
  weight.value = n;
  showWeight();
}
$("language").addEventListener("click", () => {
  zh = !zh;
  localize();
  if (location.protocol === "https:" || location.protocol === "http:") {
    const url = new URL(location.href);
    url.searchParams.set("lang", zh ? "zh" : "en");
    history.replaceState(null, "", url);
  }
});
weight.addEventListener("input", showWeight);
$("reset").addEventListener("click", () => setWeight(15));
for (const b of presets) b.addEventListener("click", () => setWeight(b.dataset.weight));
localize();
