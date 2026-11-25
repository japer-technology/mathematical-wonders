"""Render build/fit/extract.json as one self-contained page.

    python tools/wonders/fit_view.py

Writes build/fit/view.html: every wonder at every page size, with what it carries,
what it drops, and how much room is left.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "build" / "fit" / "extract.json"
OUT = ROOT / "build" / "fit" / "view.html"

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>What fits at each size</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; background: transparent; color: var(--foreground); font-family: inherit; font-size: 13px; }
  h2 { font-size: 15px; font-weight: 600; margin: 0 0 2px; letter-spacing: -0.01em; }
  .sub { margin: 0 0 12px; color: var(--muted-foreground); font-size: 12.5px; line-height: 1.45; max-width: 68ch; }
  .bar { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; margin-bottom: 12px; }
  select { font: inherit; font-size: 12.5px; padding: 4px 8px; border: 1px solid var(--border);
           background: var(--card); color: var(--foreground); border-radius: 4px; }
  .agg { display: grid; grid-template-columns: repeat(auto-fit, minmax(118px, 1fr)); gap: 8px; margin-bottom: 14px; }
  .agg div { border: 1px solid var(--border); border-radius: 4px; padding: 6px 8px; }
  .agg b { display: block; font-size: 15px; font-variant-numeric: tabular-nums; }
  .agg span { color: var(--muted-foreground); font-size: 11px; text-transform: uppercase; letter-spacing: 0.06em; }
  .agg i { font-style: normal; font-size: 10.5px; color: var(--muted-foreground); font-weight: 400; }
  .wrap { border: 1px solid var(--border); border-radius: 4px; overflow: auto; max-height: 440px; }
  table { border-collapse: collapse; width: 100%; font-size: 12.5px; }
  thead th { position: sticky; top: 0; background: var(--card); text-align: left; font-weight: 600;
             font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.07em;
             color: var(--muted-foreground); padding: 6px 8px; border-bottom: 1px solid var(--border); z-index: 1; }
  td { padding: 5px 8px; border-bottom: 1px solid var(--border); vertical-align: top; }
  tbody tr { cursor: pointer; }
  tbody tr:hover td { background: color-mix(in srgb, var(--accent) 6%, transparent); }
  tbody tr.on td { background: color-mix(in srgb, var(--accent) 11%, transparent); }
  td.n { font-variant-numeric: tabular-nums; color: var(--muted-foreground); white-space: nowrap; }
  .chip { display: inline-block; border: 1px solid var(--border); border-radius: 3px; padding: 0 5px;
          margin: 1px 3px 1px 0; font-size: 11.5px; color: var(--muted-foreground); }
  .chip.have { border-color: var(--accent); color: var(--accent); }
  .chip.img { border-color: var(--accent); color: var(--accent); font-variant-numeric: tabular-nums; }
  #detail { margin-top: 14px; border: 1px solid var(--border); border-radius: 4px; padding: 10px 12px; display: none; }
  #detail.on { display: block; }
  #detail h3 { margin: 0 0 2px; font-size: 13.5px; font-weight: 600; }
  #detail .meta { color: var(--muted-foreground); font-size: 12px; margin-bottom: 8px; }
  .stack { display: flex; height: 26px; border: 1px solid var(--border); border-radius: 3px; overflow: hidden; }
  .seg { height: 100%; display: flex; align-items: center; justify-content: center; font-size: 10px;
         color: var(--card); overflow: hidden; white-space: nowrap; }
  .seg.have { background: var(--accent); }
  .seg.gone { background: repeating-linear-gradient(45deg, var(--border), var(--border) 3px, transparent 3px, transparent 6px); color: var(--muted-foreground); }
  .seg.free { background: transparent; }
  .legend { margin-top: 6px; color: var(--muted-foreground); font-size: 11.5px; }
</style>
</head>
<body>
<h2>What fits at each page size</h2>
<p class="sub">Every height is typeset, not estimated: each page is composed with the real
templates and measured. Choose a page size to see what each wonder carries, what it drops, and
the room left over.</p>
<div class="bar">
  <label for="size">Page size</label>
  <select id="size"></select>
  <span id="sizedesc" class="sub" style="margin:0"></span>
</div>
<div class="agg" id="agg"></div>
<div class="wrap">
  <table>
    <thead><tr><th style="width:46px">№</th><th>Wonder</th><th>Carried</th><th style="width:78px">Image</th><th style="width:64px">Left</th></tr></thead>
    <tbody id="rows"></tbody>
  </table>
</div>
<div id="detail"></div>
<script id="data" type="application/json">__DATA__</script>
<script>
const D = JSON.parse(document.getElementById("data").textContent);
const IT = D.items, SZ = D.sizes, ROWS = D.rows;
const TITLE = {}; D.entries.forEach(e => TITLE[e.id] = e.title);
const NICE = { head:"kicker", formula:"formula", title:"title", connection:"connection",
               summary:"summary", symbols:"symbols", connections:"links",
               claims:"claims", people:"people", caption:"caption" };
const bySize = {};
ROWS.forEach(r => { (bySize[r[1]] = bySize[r[1]] || []).push(r); });

const sel = document.getElementById("size");
SZ.forEach((s, i) => {
  const o = document.createElement("option");
  o.value = i; o.textContent = `${s.label} · ${s.page_w}×${s.page_h} mm · ${s.tier}`;
  sel.appendChild(o);
});
const start = SZ.findIndex(s => s.name === "royal");
sel.value = start >= 0 ? start : 0;

function agg(i) {
  const rows = bySize[i] || [];
  const counts = IT.map((_, k) => rows.filter(r => r[2].includes(IT[k])).length);
  const imgs = {};
  rows.forEach(r => { const t = r[4] || 0; imgs[t] = (imgs[t] || 0) + 1; });
  const top = Object.keys(imgs).sort((a, b) => imgs[b] - imgs[a])[0];
  const el = document.getElementById("agg");
  el.innerHTML = counts.map((c, k) =>
    `<div><b>${c}<i>/256</i></b><span>${NICE[IT[k]]}</span></div>`
  ).join("") + `<div><b>${top == 0 ? "none" : top}<i> mm</i></b><span>image</span></div>`;
}

function chips(r) {
  const carried = r[2].filter(k => k !== "image");
  return carried.map(k => `<span class="chip have">${NICE[k] || k}</span>`).join("");
}

function list(i) {
  const rows = bySize[i] || [];
  document.getElementById("rows").innerHTML = rows.map(r => `
    <tr data-id="${r[0]}">
      <td class="n">${r[0]}</td>
      <td>${TITLE[r[0]] || ""}</td>
      <td>${chips(r)}</td>
      <td>${r[4] ? `<span class="chip img">${r[4]}</span>` : ""}</td>
      <td class="n">${r[6].toFixed(1)}</td>
    </tr>`).join("");
  document.querySelectorAll("#rows tr").forEach(tr =>
    tr.addEventListener("click", () => detail(tr.dataset.id, i)));
}

function detail(id, i) {
  const r = (bySize[i] || []).find(x => x[0] === id);
  if (!r) return;
  document.querySelectorAll("#rows tr").forEach(tr => tr.classList.toggle("on", tr.dataset.id === id));
  const avail = r[7];
  const costs = {}; IT.forEach((k, j) => costs[k] = r[8 + j]);
  const parts = [];
  let used = 0;
  IT.forEach(k => {
    if (r[2].includes(k) && costs[k] > 0) {
      parts.push({ k, mm: costs[k], have: true }); used += costs[k];
    } else if (r[3].includes(k) && costs[k] > 0) {
      parts.push({ k, mm: costs[k], have: false });
    }
  });
  if (r[4]) { parts.push({ k: "image", mm: r[4], have: true }); used += r[4]; }
  const total = Math.max(avail, used);
  const seg = parts.map(p => {
    const pct = 100 * p.mm / total;
    return `<div class="seg ${p.have ? "have" : "gone"}" style="width:${pct}%" title="${NICE[p.k] || p.k}: ${p.mm.toFixed(1)} mm">${pct > 7 ? (NICE[p.k] || p.k) : ""}</div>`;
  }).join("");
  const free = Math.max(0, avail - used);
  const d = document.getElementById("detail");
  d.classList.add("on");
  d.innerHTML = `
    <h3>${id} · ${TITLE[id] || ""}</h3>
    <div class="meta">${r[5].toFixed(1)} mm of ${avail.toFixed(1)} mm used · ${free.toFixed(1)} mm free ·
      image floor ${r[8 + IT.length]} mm</div>
    <div class="stack">${seg}<div class="seg free" style="width:${100 * free / total}%"></div></div>
    <div class="legend">Solid: carried. Hatched: dropped, with the height it would need.
      ${r[3].length ? "Dropped — " + r[3].map(k => NICE[k] || k).join(", ") : "Nothing dropped."}</div>`;
}

function render() {
  const i = +sel.value;
  const s = SZ[i];
  document.getElementById("sizedesc").textContent =
    `text measure ${s.maxw} mm · body ${s.body} pt · ${s.per} wonder${s.per > 1 ? "s" : ""} per page`;
  agg(i); list(i);
  document.getElementById("detail").classList.remove("on");
}
sel.addEventListener("change", render);
render();
</script>
</body>
</html>
"""


def main() -> int:
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    OUT.write_text(PAGE.replace("__DATA__", json.dumps(payload, ensure_ascii=False)), encoding="utf-8")
    print(f"{OUT} — {OUT.stat().st_size / 1024 / 1024:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
