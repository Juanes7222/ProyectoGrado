# Evidencia de la campaña incorporada a la tesis

La instantánea reúne la campaña del 17 de noviembre de 2026, hora de Colombia,
procedente de `../riscv-rv32im-fpga/build/reports/latest`. El informe de origen
se generó el 18 de noviembre a las 00:29:10 UTC, que corresponde al 17 de
noviembre a las 19:29:10 en Colombia. Se conserva intacta la instantánea
anterior en `evidence/results_2026-11-12/`.

Las diez compilaciones, cinco semillas por microarquitectura, identifican
la revisión de RTL `a133e36b` y la huella
`94c478e515da704c298d26560273d24b05d871ba3d45543d31859e324dbd9d60`.
Utilizan el mismo ejecutable de CoreMark de 2000 iteraciones y las mismas
entradas dentro de cada microarquitectura. Los manifiestos originales
identifican los archivos, el programa y el cierre de cada réplica. La tabla
de trazabilidad muestra esas horas de cierre en UTC.

`summary/` conserva los CSV del informe comprobado. `results/` contiene
manifiestos de las diez compilaciones, resúmenes de ajuste, informes
temporales, registros de los programas de evaluación y las observaciones
físicas seleccionadas. También conserva la evidencia funcional de CoreMark
y los resultados nominales de comprobación temporal. `verification/`
contiene las salidas XML de las tres suites de verificación.

`calculated.json` contiene las estadísticas recalculadas desde los datos
primarios, los cinco cocientes pareados por programa, las holguras del
procesador y los períodos realmente restringidos. `source_hashes.json`
identifica los archivos importados y las entradas del informe que se
comprobaron. `inputs_single_cycle.tar.gz` e `inputs_pipeline.tar.gz`
conservan las entradas de la quinta compilación de cada arquitectura.
Los bitstreams físicos de CoreMark coinciden con esas quintas compilaciones.
Los bitstreams y ejecutables de gran tamaño permanecen en el repositorio
experimental y se comprueban por sus huellas durante la importación.

La frecuencia máxima se estima en el modelo lento de 1100 mV y 85 °C. Las
restricciones nominales representan una entrada física de 50 MHz y relojes
de procesador de 40 MHz en monociclo y 50 MHz en segmentada. Las
observaciones físicas no prueban operación a las frecuencias máximas
estimadas. El análisis temporal se interpreta bajo sus restricciones y
excepciones declaradas; no es una medición eléctrica de las pistas.

Para reconstruir las tablas, las fuentes de las figuras y esta instantánea
desde el informe de origen se ejecuta el siguiente comando en la raíz de
la tesis.

```powershell
python scripts/update_results_chapter.py
```

El script verifica los hashes del informe y sus entradas, los artefactos
de las diez compilaciones, las fuentes y el programa comunes, los estados
de simulación comparados con el modelo y las diez observaciones físicas
seleccionadas. No ejecuta nuevas mediciones. Las cifras de la prosa se
contrastan con `calculated.json` y los CSV. La compilación de los PDF se
realiza con `build.ps1` en PowerShell 7.

Una sola observación seleccionada por programa y arquitectura no permite
estimar la dispersión de ejecuciones físicas repetidas. El estado de salida
de CoreMark acredita sus comprobaciones CRC conjuntas; no contiene capturas
de los CRC individuales ni constituye una puntuación oficial del programa.
