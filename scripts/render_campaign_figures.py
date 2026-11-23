"""Render the thesis figures and appendix from the validated campaign."""

import csv
import hashlib
import json
from pathlib import Path
from statistics import mean, stdev

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence/campana_fisica_2026-11-20"
FIGURES = ROOT / "figures/diagrams"
LABELS = {
    "raw_stress": "Dependencias",
    "load_use_stress": "Carga y uso",
    "branch_stress": "Saltos",
    "m_ext_stress": "Extensión M",
    "coremark": "CoreMark (2000)",
}
ARCHITECTURES = ("single_cycle", "pipeline")
MONO_COLOR = "#245078"
SEG_COLOR = "#A94A30"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.axisbelow": True,
                     "pdf.fonttype": 42})


def load_csv(name, manifest):
    relative = f"results/{name}.csv"
    path = EVIDENCE / relative
    if hashlib.sha256(path.read_bytes()).hexdigest() != manifest["outputs"][relative]:
        raise ValueError(f"El archivo difiere del informe validado: {path.name}")
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def finish(fig, name):
    fig.savefig(FIGURES / f"fig_campaign_{name}.pdf", bbox_inches="tight", pad_inches=.09)
    plt.close(fig)


def bars(ax, labels, mono, seg, ylabel):
    ticks = range(len(labels))
    ax.bar([x - .19 for x in ticks], mono, .36, label="Monociclo",
           color=MONO_COLOR)
    ax.bar([x + .19 for x in ticks], seg, .36, label="Segmentada",
           color=SEG_COLOR, edgecolor="white", hatch="//")
    ax.set_xticks(ticks, labels)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color=".88", linewidth=.7)


def write_appendix(observations, pairs):
    rows = []
    for program, label in LABELS.items():
        for seed in range(1, 6):
            mono, seg = [observations[program, arch, seed] for arch in ARCHITECTURES]
            pair = pairs[program, seed]
            cells = [label if seed == 1 else "", str(seed),
                     rf"\num{{{float(mono['fmax_mhz']):.2f}}}",
                     rf"\num{{{float(seg['fmax_mhz']):.2f}}}",
                     rf"\num{{{float(pair['nominal_speedup']):.4f}}}",
                     rf"\num{{{float(pair['projected_speedup']):.4f}}}"]
            rows.append(" & ".join(cells) + r" \\")
        if program != "coremark":
            rows.append(r"\addlinespace[0.35em]")
    text = "\n".join(rows) + "\n"
    (ROOT / "tables/tab_physical_seed_rows.tex").write_text(text, encoding="utf-8")


def main():
    manifest = json.loads((EVIDENCE / "manifest.json").read_text(encoding="utf-8"))
    if manifest["status"] != "checked":
        raise ValueError("Se requiere el informe validado de la campaña.")
    observations = {
        (row["program"], row["architecture"], int(row["replica_seed"])): row
        for row in load_csv("physical_observations", manifest)
    }
    pairs = {(row["program"], int(row["seed"])): row
             for row in load_csv("physical_seed_pairs", manifest)}
    resources = {(row["arch"], row["metric"]): float(row["mean"])
                 for row in load_csv("results_statistics", manifest)}
    seeds = range(1, 6)

    fig, ax = plt.subplots(figsize=(6.4, 2.6), layout="constrained")
    bars(ax, list(seeds), *[
        [float(observations["coremark", arch, s]["fmax_mhz"]) for s in seeds]
        for arch in ARCHITECTURES
    ], "Frecuencia máxima (MHz)")
    ax.set_xlabel("Semilla de ubicación y enrutamiento")
    ax.set_ylim(0, 76)
    ax.legend(frameon=False, ncol=2, loc="upper left")
    finish(fig, "fmax")

    fig, ax = plt.subplots(figsize=(6.4, 2.6), layout="constrained")
    bars(ax, ["ALM", "Registros"], *[
        [resources[arch, metric] for metric in ("alms", "registers")]
        for arch in ARCHITECTURES
    ], "Cantidad media")
    ax.set_ylim(0, 11600)
    ax.legend(frameon=False, ncol=2, loc="upper left")
    finish(fig, "resources")

    fig, (cpi, rate) = plt.subplots(2, sharex=True, figsize=(6.7, 4.5), layout="constrained")
    for ax, field, scale, ylabel in [
        (cpi, "cpi_exact", 1, "Ciclos por instrucción"),
        (rate, "instructions_per_second", 1e6, "Millones de instr./s"),
    ]:
        bars(ax, list(LABELS.values()), *[
            [float(observations[name, arch, 1][field]) / scale for name in LABELS]
            for arch in ARCHITECTURES
        ], ylabel)
    cpi.legend(frameon=False, ncol=2, loc="upper left")
    cpi.set_ylim(0, 9.5)
    finish(fig, "performance")

    fig, ax = plt.subplots(figsize=(6.7, 3.0), layout="constrained")
    y = list(range(len(LABELS)))
    nominal = [float(pairs[name, 1]["nominal_speedup"]) for name in LABELS]
    projected = [[float(pairs[name, s]["projected_speedup"]) for s in seeds] for name in LABELS]
    ax.scatter(nominal, [i - .13 for i in y], color=MONO_COLOR, marker="o", label="En placa a 40/50 MHz")
    ax.errorbar([mean(g) for g in projected], [i + .13 for i in y],
                xerr=[stdev(g) for g in projected], fmt="s", capsize=3,
                color=SEG_COLOR, label="Proyección a Fmax (media ± desviación)")
    ax.axvline(1, color=".30", ls="--", lw=1)
    ax.set_yticks(y, list(LABELS.values()))
    ax.invert_yaxis()
    ax.set_xlabel("Aceleración de la segmentada")
    ax.grid(axis="x", color=".88", linewidth=.7)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(.5, -.22), ncol=2, fontsize=8)
    finish(fig, "speedup")
    write_appendix(observations, pairs)


if __name__ == "__main__":
    main()
