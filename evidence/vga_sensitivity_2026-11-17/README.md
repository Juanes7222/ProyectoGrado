# Diagnóstico complementario de la interfaz VGA

Esta evidencia corresponde a dos candidatos adicionales, uno por arquitectura,
ajustados con semilla 5 el 13 de noviembre de 2026 y analizados el 17 de noviembre.
Base de RTL: `75d5c22`; Quartus Prime 25.1std.0; 4096/1024 palabras de memoria;
`TOHOST_ADDR=0x6000`. No sustituye la evidencia de desempeño de noviembre 10/12.

Cada directorio contiene los 120 casos de sensibilidad, la comprobación global,
el resumen y el manifiesto que identifica los informes y el SOF. Los informes
completos, las fuentes del análisis y los candidatos se conservan en
`build/vga_sensitivity_2026-11-17/` del repositorio experimental. Las huellas
de esos archivos permiten vincular esta síntesis de resultados con el conjunto
completo; no se versionan los bitstreams en el documento.

La tabla archivada `vga_sensitivity_table.tex` se deriva de los dos `summary.csv`, con
el presupuesto de desfase nominal de ±0,5 ns. Las cargas 10/20 pF son
hipótesis de sensibilidad, no medidas ni cotas garantizadas del fabricante.
El margen calculado y la aceptación del modelo no constituyen validación
eléctrica incondicional de la placa.

El procedimiento respalda los objetivos de visualización y comparación
experimental. No añade caracterización eléctrica, experimentos docentes,
ni variables de rendimiento a los objetivos del anteproyecto.

La correspondencia de afirmaciones y fuentes está en [citation_audit.md](citation_audit.md).

## Alcance editorial

El detalle eléctrico se conserva como documentación técnica complementaria,
fuera del cuerpo de la tesis. `implementation_notes.tex`,
`methodology_notes.tex` y `diagnostic_notes.tex` conservan el desarrollo que
se retiró del manuscrito; sus referencias internas corresponden a aquella
organización del texto. No se incluyen en la compilación de `main.tex`.
Los ADR 059/060 y el protocolo de reproducción permanecen en la documentación
del repositorio experimental. Se mantienen las correcciones del hardware,
la automatización y la evidencia; el análisis de sensibilidad no se presenta
como experimento central ni como objetivo adicional de la tesis.
