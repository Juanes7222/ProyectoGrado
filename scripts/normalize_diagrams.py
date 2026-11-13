"""Adapta cada leyenda a su diagrama y limita las figuras al área de texto.

Es idempotente: conserva coordenadas y conexiones y no reescribe archivos
que ya están normalizados. Ejecutar desde cualquier directorio.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = ROOT / "figures/diagrams/modules"


def update(path, transform):
    original = path.read_text(encoding="utf-8")
    revised = transform(original)
    if revised != original:
        path.write_text(revised, encoding="utf-8")
        print(path.relative_to(ROOT))


def normalize_module(text):
    text = re.sub(r"^\\node\[nombre\].*?;\n", "", text, flags=re.M)
    text = re.sub(r"^\\node\[marco, fit=.*?;\n", "", text, flags=re.M)
    # No se cuentan comentarios ni las muestras de la propia leyenda.
    circuit = re.sub(r"(?<!\\)%.*", "", text)
    entries = [style for style in (
        "bus", "senal", "reloj", "bloque", "registro", "memoria", "control"
    ) if re.search(r"\b(?:draw|node)\[\s*" + style + r"(?:,|\])", circuit)]
    if re.search(r"\\fill\b[^;]*\bcircle\b", circuit):
        entries.append("union")
    if re.search(r"\bnode\[ancho(?:,[^]]*)?\][^;]*?\{\s*\d+\s*\}", circuit):
        entries.append("ancho")
    legend = "\\modulelegend{" + ",".join(entries) + "}"
    if r"\modulelegend" in text:
        text = re.sub(r"\\modulelegend(?:\{[^}]*\})?", lambda _: legend, text)
    else:
        text = text.replace(r"\end{tikzpicture}", legend + "\n\\end{tikzpicture}")
    return text


def normalize_includes(text):
    text = re.sub(
        r"\\makebox\[\\textwidth\]\[c\]\{"
        r"(\\includegraphics(?:\[[^]]*\])?\{figures/diagrams/[^}]+\})\}",
        r"\1", text)
    return re.sub(
        r"\\includegraphics(?:\[[^]]*\])?"
        r"\{(figures/diagrams/(?:modules/[^}]+|(?:single_cycle|pipeline)_blocks\.pdf))\}",
        r"\\blockdiagram{\1}", text)


def main():
    for path in sorted(MODULES.rglob("*.tex")):
        if path.name != "module_style.tex":
            update(path, normalize_module)
    paths = [ROOT / "chapters/04_implementation.tex"]
    paths.extend(sorted((ROOT / "chapters/04_implementation").glob("*.tex")))
    for path in paths:
        update(path, normalize_includes)


if __name__ == "__main__":
    main()
