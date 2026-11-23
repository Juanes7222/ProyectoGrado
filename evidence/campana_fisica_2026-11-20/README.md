# Campaña física validada el 20 de noviembre de 2026

Esta copia conserva los resultados de 50 observaciones de dos
microarquitecturas y cinco cargas, con cinco semillas por combinación.
El informe original fue generado a las 21:29 UTC a partir de la revisión
identificada por la huella RTL
`b6e6ced0bde13209806ab4f7be628d284f68a7538de3ad5b46d1518040a53f24`.

- [Informe validado](report.md) con los resultados principales y el estado del cierre.
- [Observaciones físicas](results/physical_observations.csv) con los ciclos, instrucciones retiradas, relojes, frecuencias máximas estimadas y referencias a los artefactos de captura.
- [Comparaciones por semilla](results/physical_seed_pairs.csv) con los 25 pares, sus tiempos y las aceleraciones observadas y proyectadas.
- [Estadísticas de caracterización](results/results_statistics.csv) y [resultados de verificación](results/results_verification.csv).
- [Manifiesto original](manifest.json) con las huellas de las entradas y salidas del informe. Las rutas absolutas corresponden al entorno de campaña. Los bitstreams, ejecutables e informes de cada semilla se conservan en el repositorio del procesador, en las ubicaciones indicadas por las observaciones.

Se comprobó la correspondencia de los archivos copiados con las huellas
de salida del manifiesto. El CPI se reconstruye como ciclos divididos
por instrucciones retiradas. La tasa en millones de instrucciones por
segundo se obtiene al dividir el reloj en MHz por el CPI. Se usaron
40 MHz para el monociclo y 50 MHz para la segmentada. La proyección
de cada par usa las frecuencias máximas estimadas de sus bitstreams.
