# Evidencia de la corrección funcional

Los tres informes XML y `verify.log` proceden de una ejecución completa
de `scripts/run_experiment.py --stages verify --report-mode diagnostic`
en el repositorio del procesador. `summary.json` registra las huellas
de las fuentes, las pruebas y los informes archivados.

Se aprobaron 120 casos comunes con monociclo, 51 específicos de monociclo
y 97 de la arquitectura segmentada. Los 268 casos no incluyen pruebas
omitidas ni fallos aceptados como esperados. Las 60 pruebas de
`riscv-tests` aprobaron en cada arquitectura. Las nueve pruebas nuevas de
excepciones se ejecutaron en ambos diseños y ya forman parte del total.

Esta evidencia demuestra los comportamientos ejercitados por esos
programas. No demuestra cobertura exhaustiva, implementación completa
de la arquitectura privilegiada ni ejecución física del RTL corregido.
La comparación anterior se conserva en `../results_2026-11-17`.
