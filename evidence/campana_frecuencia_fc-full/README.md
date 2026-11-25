# Evidencia consolidada de la campaña definitiva

La exportación académica de `fc-full` se obtiene de los manifiestos,
informes y arranques conservados en `results/frequency_campaign/fc-full/`
del repositorio del procesador. La evaluación abarcó 50 configuraciones,
100 arranques y 25 pares.

- [Resultados consolidados](data/results.json) con las observaciones elegidas,
  los puntos de reloj y su decisión, las comparaciones, los estadísticos y
  las referencias a la evidencia de cada arranque.
- [Manifiesto de la exportación](source_manifest.json) con las huellas
  SHA-256 de las fuentes importadas, el archivo de datos y el vínculo
  al manifiesto de campaña. El paquete completo y la evidencia primaria
  permanecen en el repositorio del procesador.
- [Fuentes LaTeX](latex) utilizadas para las gráficas PGFPlots, las
  tablas y las cifras de CoreMark del resumen y el *abstract*.

Los valores del capítulo, las gráficas y la tabla por semilla se obtuvieron de
los datos a precisión completa. El cálculo de los tiempos utiliza `C/f`
con la frecuencia nominal de la configuración validada. Las aceleraciones
originales y proyectadas se cotejaron con el registro de la
[campaña física original](../campana_fisica_2026-11-20/README.md).
La composición del CPI de los sintéticos utiliza el balance
reconstruido para los ejecutables y la revisión RTL identificados por
sus huellas. El exportador contrasta la suma de los componentes con
los contadores totales de cada microarquitectura.

Para actualizar las fuentes, ejecute `make frequency-export FREQUENCY_ID=fc-full`
en el repositorio del procesador y `python scripts/import_frequency_campaign.py`
en la raíz de la tesis. El segundo comando comprueba las huellas y usa la
exportación del repositorio vecino por defecto. Acepta también la ruta de otra
copia del paquete. La compilación habitual del manuscrito incluye las gráficas
mediante `\input` y las filas de las tablas mediante `\inputtablerows`.

## Auditorías utilizadas en el manuscrito

- [Comparación de fuentes](auditoria_fuentes.csv). Cada fila corresponde
  a una combinación de programa, microarquitectura y semilla. Se comparan
  las huellas de los archivos RTL y de síntesis de la microarquitectura
  activa y de sus módulos compartidos. La comparación usa `meta.json`
  de la campaña preliminar y `frozen_inputs.json` de `fc-full`. Los
  archivos de programa y las entradas generadas se registran por separado
  en los manifiestos de la campaña. Las rutas del manifiesto preliminar
  son relativas a `results/` y las del definitivo, a `fc-full/`.
- [Rutas de establecimiento](auditoria_temporal.csv). Para cada uno de los
  50 candidatos seleccionados se conservó la primera ruta de cada uno de
  los informes de establecimiento del reloj del procesador para las cuatro
  esquinas (`slow_85C`, `slow_0C`, `fast_85C`, `fast_0C`). El CSV registra
  la de menor holgura entre las cuatro, sus extremos, la separación nominal
  entre flancos y la huella del informe. Las rutas son relativas a `fc-full/`.
  La selección de candidatos puede consultarse en `academic/data/candidates.csv`.
