"""Normaliza la geometría de los diagramas de módulos.

1. Elimina el marco de tamaño fijo de cada diagrama y lo sustituye por un
   marco que se ajusta al contenido, de modo que la figura no tenga zonas
   vacías.
2. Incluye las figuras del capítulo a tamaño natural, para que el texto de
   todos los diagramas quede al mismo cuerpo.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
MODULOS = RAIZ / "figures" / "diagrams" / "modulos"
CAPITULO = RAIZ / "chapters" / "04_implementation.tex"

FIT = r"\node[marco, fit={(current bounding box)}, inner sep=9pt] {};"

cambiados = 0
for tex in sorted(MODULOS.rglob("*.tex")):
    if tex.name == "estilo_modulo.tex":
        continue
    lineas = tex.read_text(encoding="utf-8").splitlines()
    salida = []
    for linea in lineas:
        if r"\draw[marco] (0,0) rectangle" in linea:
            continue
        if linea.strip() == r"\end{tikzpicture}" and FIT not in salida:
            salida.append(FIT)
        salida.append(linea)
    tex.write_text("\n".join(salida) + "\n", encoding="utf-8")
    cambiados += 1

texto = CAPITULO.read_text(encoding="utf-8")
lineas = []
for linea in texto.splitlines():
    if "figures/diagrams/modulos" in linea:
        linea = re.sub(r"\[width=[0-9.]*\\textwidth\]", "", linea)
    lineas.append(linea)
CAPITULO.write_text("\n".join(lineas) + "\n", encoding="utf-8")

print(f"diagramas normalizados: {cambiados}")
print("incluidas sin escala:", CAPITULO.read_text(encoding='utf-8').count("figures/diagrams/modulos"))
