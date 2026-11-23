# Rutas temporales de la campaña final

Estos informes amplían la explicación de las rutas del procesador de la
campaña congelada en `evidence/results_2026-11-17/`. No representan nuevas
síntesis, mediciones físicas ni réplicas adicionales.

Se copiaron las bases ajustadas de los proyectos del repositorio experimental
a `out_dir/correcciones_academicas/timing_work/`. Antes de consultarlas se
comprobó que sus archivos SOF coincidieran byte a byte con los de la réplica
cinco. También se comparó el resumen de ajuste, excluyendo la línea de fecha.
Las entradas de diseño y restricciones se recuperaron de `inputs.tar.gz` de
la réplica correspondiente. Los informes temporales ordinarios del directorio
de trabajo original tienen fechas de análisis posteriores, por lo que no se
usaron sus marcas de tiempo como identificación de la campaña.

La consulta se efectuó con Quartus Prime 25.1std.0 sobre el modelo lento de
1100 mV y 85 °C. Se filtraron las rutas por el reloj del procesador. La
holgura mínima obtenida fue de 1,795 ns en monociclo y 3,988 ns en segmentada,
coincidente con el resumen de temporización conservado de la réplica cinco.
Se conservan también las consultas de transferencias entre flancos opuestos.

La primera ruta monociclo enlaza la salida de instrucciones con el registro
de dirección de datos y atraviesa el sumador de la ALU. Su relación temporal
es de 12,500 ns y su retardo de datos de 9,320 ns. La primera ruta segmentada
parte de `wb_csr_addr[10]` y llega a `mem_alu_result[26]`. Incluye lectura de
CSR, selección y derivación del resultado, y lógica del multiplicador.
Su relación temporal es de 20,000 ns y su retardo de datos de 15,404 ns.

`manifest.json` identifica las huellas de los SOF de referencia y los informes
exportados. El origen completo de cada ruta permanece en `cpu_setup.rpt`.
La tabla del manuscrito utiliza nombres funcionales abreviados y no pretende
atribuir los mismos extremos a todas las semillas. La selección de una ruta
estática no demuestra que todas sus combinaciones lógicas sean recorridas
durante un programa concreto.

La preparación puede repetirse desde la raíz de la tesis si las bases del
repositorio experimental siguen correspondiendo a esos SOF.

```powershell
python evidence/critical_paths_2026-11-17/preparar_temporizacion.py
```

La consulta de cada proyecto utiliza `rutas_procesador.tcl` y recibe tres
argumentos, el directorio absoluto de la copia del proyecto, la arquitectura
(`single_cycle` o `pipeline`) y el directorio absoluto de salida. Por ejemplo,
para la arquitectura segmentada se ejecutó la siguiente consulta desde la
raíz de la tesis.

```powershell
& 'C:/altera_lite/25.1std/quartus/bin64/quartus_sta.exe' -t `
  "$PWD/evidence/critical_paths_2026-11-17/rutas_procesador.tcl" `
  "$PWD/out_dir/correcciones_academicas/timing_work/pipeline/synthesis/pipeline" `
  pipeline "$PWD/out_dir/correcciones_academicas/pipeline"
```

La copia de los proyectos permite que los archivos auxiliares que escribe
Quartus permanezcan dentro del espacio de trabajo de la tesis. El script
consulta la base ajustada y no ejecuta compilación ni programación de placa.
