# Evidencia del capítulo de resultados

Instantánea de la campaña incorporada el 12 de noviembre de 2026 desde
`../riscv-rv32im-fpga`. El informe verificado de origen es
`build/reports/latest`, generado a las 12:47:19 UTC de ese día.

`summary/` conserva los CSV del informe comprobado. `results/` conserva los
manifiestos, los resúmenes originales de ajuste, los conteos de simulación,
las observaciones físicas y la evidencia funcional. `verification/` conserva
las tres salidas XML de los bancos de pruebas. `source_hashes.json` identifica
los archivos originales comprobados y `calculated.json` contiene las métricas
recalculadas sin redondeo intermedio.

Los bitstreams, ejecutables y reportes temporales completos permanecen en el
repositorio experimental. Se comprobaron sus hashes al importar los datos;
no se duplican los archivos de configuración de gran tamaño. Las rutas del
manifiesto original están en formato WSL. El script las convierte a rutas
del repositorio de origen para comprobarlas en Windows.

`inputs_single_cycle.tar.gz` e `inputs_pipeline.tar.gz` conservan las entradas
congeladas de la réplica cinco de cada arquitectura, incluidas las fuentes,
las imágenes y el ejecutable utilizado. Sus hashes corresponden a los
manifiestos. Estas entradas identifican la implementación de la campaña
sin sustituir la copia antigua del submódulo que conserva trabajo local.
El repositorio experimental consultado identifica la revisión `ec8c756`,
posterior a la revisión de síntesis. Las huellas de los archivos congelados
fijan la procedencia de cada réplica.

Para reconstruir las tablas, las fuentes de las figuras y esta instantánea
desde la evidencia original, ejecutar desde la raíz de la tesis

```powershell
python scripts/update_results_chapter.py
```

El script verifica los hashes de las entradas y salidas del informe, los
artefactos de las diez réplicas, la igualdad de sus fuentes y ejecutable,
los contadores, los seis pares de programas validados y las observaciones
físicas seleccionadas. No ejecuta síntesis, simulaciones ni pruebas físicas.
La compilación de los PDF se realiza después mediante `build.ps1` con
PowerShell 7.

Se conserva como entrada el informe original completo, pero su tabla de rutas
críticas reutiliza reportes históricos. Esos retardos no se incorporan al
capítulo nuevo. La tabla temporal del capítulo se extrae directamente de los
reportes `timing.rpt` de las nuevas réplicas.
