import "./base.css";
import "./style.css";
import { loadData, type StudyData } from "./data";
import { downloadJson } from "./export";
import { Playback, reducedMotion } from "./playback";
import { readPrefs, writePrefs } from "./prefs";

type Alg = "rwr" | "rl";
interface SetRow { rng_seed: number; median_ped: number; mean_seed_neighbours: number }
interface Setting { true_median_ped: number; random_mean_of_medians: number; true_mean_seed_neighbours: number; random_mean_seed_neighbours: number; sets: SetRow[] }

const PREFS_KEY = "provenance-tracing-prefs";
const LABEL: Record<Alg, string> = { rwr: "RWR, alpha 0.49, STRING", rl: "RL, alpha 1.0, STRING" };
const CLAIMS: Record<Alg, string[]> = { rwr: ["C1", "C2", "C5"], rl: ["C4", "C5"] };

const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const chart = document.querySelector<HTMLElement>("#chart")!;
const caption = document.querySelector<HTMLElement>("#chart-caption")!;
const select = document.querySelector<HTMLSelectElement>("#set-select")!;
const ledger = document.querySelector<HTMLElement>("#ledger")!;
const table = document.querySelector<HTMLTableElement>("#set-table")!;
const playBtn = document.querySelector<HTMLButtonElement>("#play")!;
const pauseBtn = document.querySelector<HTMLButtonElement>("#pause")!;
const playState = document.querySelector<HTMLElement>("#playstate")!;

let data: StudyData;
let alg: Alg = "rwr";
let index = 0;
let wired = false;
const fmt = (x: number, d = 3) => x.toFixed(d);
const setting = (): Setting => (data.settings as Record<Alg, Setting>)[alg];

function validate(d: StudyData): void {
  const s = d.settings as Record<string, Setting> | undefined;
  for (const a of ["rwr", "rl"]) if (!s?.[a] || !Array.isArray(s[a].sets) || s[a].sets.length === 0) throw new Error("missing settings");
}

function drawChart(): void {
  const st = setting();
  const all = [...st.sets.map((r) => r.median_ped), st.true_median_ped];
  const lo = Math.floor(Math.min(...all) * 100) / 100;
  const hi = Math.ceil(Math.max(...all) * 100) / 100;
  const W = 480, H = 150, L = 16, R = 16, axisY = 112;
  const x = (v: number) => L + ((v - lo) / (hi - lo)) * (W - L - R);
  const bins = new Map<number, number>();
  const dots = st.sets.map((r, i) => {
    const px = Math.round(x(r.median_ped) / 8);
    const stack = bins.get(px) ?? 0;
    bins.set(px, stack + 1);
    const cy = axisY - 10 - stack * 10;
    const sel = i === index;
    return `<circle class="dot${sel ? " selected" : ""}" data-i="${i}" cx="${px * 8}" cy="${cy}" r="${sel ? 5.5 : 3.5}"><title>RNG seed ${r.rng_seed}: median PED ${fmt(r.median_ped)}</title></circle>`;
  }).join("");
  const tx = x(st.true_median_ped).toFixed(1);
  const ticks = [lo, (lo + hi) / 2, hi].map((v) => `<text class="axis-label" x="${x(v).toFixed(1)}" y="${axisY + 22}" text-anchor="middle">${fmt(v, 2)}</text>`).join("");
  chart.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Median PED of 99 random seed sets with the true seed set marked, ${LABEL[alg]}">
    <line class="axis" x1="${L}" x2="${W - R}" y1="${axisY}" y2="${axisY}"/>${ticks}
    ${dots}
    <line class="tick" x1="${tx}" x2="${tx}" y1="${axisY - 88}" y2="${axisY + 6}"/>
    <text class="tick-label" x="${tx}" y="${axisY - 94}" text-anchor="middle">true seeds</text>
  </svg>`;
  chart.querySelectorAll<SVGCircleElement>("circle.dot").forEach((c) => c.addEventListener("click", () => choose(Number(c.dataset.i))));
  caption.textContent = `${LABEL[alg]}: median PED of the top 332 predictions for each of 99 degree-matched random seed sets (dots) and for the true seed set (vermilion tick).`;
}

function drawLedger(): void {
  const st = setting();
  const r = st.sets[index];
  const diff = st.true_median_ped - r.median_ped;
  ledger.innerHTML = `<h3>${LABEL[alg]}, random set with RNG seed ${r.rng_seed}</h3>
    <dl class="pair-list">
      <dt>Median PED, true seeds</dt><dd class="fig"><span class="mark" aria-hidden="true"></span>${fmt(st.true_median_ped)}</dd>
      <dt>Median PED, this random set</dt><dd class="fig">${fmt(r.median_ped)}</dd>
      <dt>True minus this set</dt><dd class="fig">${diff >= 0 ? "+" : ""}${fmt(diff)}</dd>
      <dt>Seed neighbours per top prediction, true seeds</dt><dd class="fig">${fmt(st.true_mean_seed_neighbours, 2)}</dd>
      <dt>Seed neighbours per top prediction, this set</dt><dd class="fig">${fmt(r.mean_seed_neighbours, 2)}</dd>
    </dl>
    <p class="note">${r.median_ped >= st.true_median_ped ? "This random set reaches the true-seed median." : "This random set stays below the true-seed median."}</p>`;
}

function drawTable(): void {
  const st = setting();
  table.innerHTML = `<caption>${LABEL[alg]}, one row per random seed set</caption>
    <thead><tr><th scope="col">RNG seed</th><th scope="col">Median PED</th><th scope="col">Seed neighbours per top prediction</th></tr></thead>
    <tbody>${st.sets.map((r) => `<tr><td>${r.rng_seed}</td><td>${fmt(r.median_ped)}</td><td>${fmt(r.mean_seed_neighbours, 2)}</td></tr>`).join("")}</tbody>`;
}

function fillSelect(): void {
  select.innerHTML = setting().sets.map((r, i) => `<option value="${i}">${r.rng_seed}</option>`).join("");
  select.value = String(index);
}

function choose(i: number): void {
  index = Math.max(0, Math.min(i, setting().sets.length - 1));
  select.value = String(index);
  drawChart();
  drawLedger();
  writePrefs(PREFS_KEY, { alg, index });
}

function setAlg(a: Alg): void {
  alg = a;
  document.querySelectorAll<HTMLInputElement>("input[name=alg]").forEach((el) => { el.checked = el.value === a; });
  fillSelect();
  drawTable();
  choose(index);
}

const playback = new Playback(12, 600, (i) => choose(i), (s) => {
  playState.textContent = s === "playing" ? "playing" : s === "paused" ? "paused" : "stopped";
  pauseBtn.hidden = s !== "playing";
  playBtn.hidden = s === "playing" || reducedMotion.matches;
});

function render(d: StudyData): void {
  validate(d);
  data = d;
  const prefs = readPrefs<{ alg: string; index: number }>(PREFS_KEY, { alg: "rwr", index: 0 });
  const a: Alg = prefs.alg === "rl" ? "rl" : "rwr";
  index = Number.isInteger(prefs.index) ? prefs.index : 0;
  playBtn.hidden = reducedMotion.matches;
  setAlg(a);
  if (wired) return;
  wired = true;
  document.querySelectorAll<HTMLInputElement>("input[name=alg]").forEach((el) => el.addEventListener("change", () => { if (el.checked) setAlg(el.value as Alg); }));
  select.addEventListener("change", () => { playback.pause(); choose(Number(select.value)); });
  playBtn.addEventListener("click", () => { playback.reset(); playback.play(); });
  pauseBtn.addEventListener("click", () => playback.pause());
  document.querySelector("#export")!.addEventListener("click", () => {
    const st = setting();
    const r = st.sets[index];
    downloadJson(`provenance-comparison-${alg}-${r.rng_seed}.json`, {
      kind: "seed-set comparison", setting: LABEL[alg], alg, rng_seed: r.rng_seed,
      set_median_ped: r.median_ped, true_median_ped: st.true_median_ped, true_minus_set: st.true_median_ped - r.median_ped,
      set_mean_seed_neighbours: r.mean_seed_neighbours, true_mean_seed_neighbours: st.true_mean_seed_neighbours,
      source: "results/runs/sealed-1/progress.jsonl via data.json",
    }, data, CLAIMS[alg]);
  });
}

async function start(): Promise<void> {
  status.hidden = false;
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    render(await loadData());
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    status.hidden = true;
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
