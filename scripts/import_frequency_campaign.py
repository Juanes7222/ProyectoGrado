"""Importa las fuentes LaTeX y los datos verificados de la exportación fc-full."""

import argparse
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_EXPORT = ROOT.parent / "riscv-rv32im-fpga/results/frequency_campaign/fc-full/academic"
DESTINATION = ROOT / "evidence/campana_frecuencia_fc-full"
FIGURES = (
    "recursos", "composicion_cpi", "incremento_ciclos", "frecuencias", "rendimiento",
    "compensacion", "aceleracion", "condiciones", "compromiso_coremark",
)
TABLE_ROWS = (
    "resumen_recursos", "balance_ciclos", "resumen_tiempos",
    "resumen_metricas", "criterio_descriptivo", "pares",
)


def import_export(source):
    manifest_bytes = (source / "manifest.json").read_bytes()
    manifest = json.loads(manifest_bytes)
    if (
        manifest["schema"] != "frequency-academic-1"
        or manifest["campaign_id"] != "fc-full"
        or not manifest["complete"]
        or manifest["selected"] != 50
        or manifest["paired"] != 25
    ):
        raise ValueError("El manuscrito requiere la exportación fc-full con 50 configuraciones y 25 pares.")

    paths = (
        "data/results.json",
        "tables/coremark_resumen.tex",
        *(f"figures/{name}.tex" for name in FIGURES),
        *(f"tables/{name}_filas.tex" for name in TABLE_ROWS),
    )
    files = {}
    for path in paths:
        raw = (source / path).read_bytes()
        if sha256(raw).hexdigest() != manifest["files"][path]:
            raise ValueError(f"La huella del archivo no coincide con el manifiesto: {path}")
        destination = DESTINATION if path.startswith("data/") else DESTINATION / "latex"
        files[destination / path] = raw
    files[DESTINATION / "source_manifest.json"] = manifest_bytes
    for path, raw in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, nargs="?", default=DEFAULT_EXPORT)
    args = parser.parse_args()
    try:
        import_export(args.source)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Fuentes y datos importados en {DESTINATION}")


if __name__ == "__main__":
    main()
