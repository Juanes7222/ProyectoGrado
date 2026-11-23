# Resultados de la campaña

Estado: evidencia de entrada comprobada para este informe.

Las frecuencias de síntesis producen proyecciones de rendimiento. Las pruebas ejecutadas delimitan el alcance funcional y no acreditan conformidad exhaustiva con la ISA.

## Verificación

| Arquitectura | Aprobadas | Fallos/errores | Total |
|---|---:|---:|---:|
| single_cycle | 171 | 0 | 171 |
| pipeline | 97 | 0 | 97 |

## Síntesis por réplicas

| Arquitectura | Réplicas con Fmax | Fmax media (MHz) | ALM media |
|---|---:|---:|---:|
| single_cycle | 5 | 46.07 | 4613.80 |
| pipeline | 5 | 60.69 | 5594.20 |

## Comparación temporal proyectada

Media de cocientes de duración pareados por semilla; la dispersión es descriptiva.

| Programa | Speedup temporal medio | Desviación muestral |
|---|---:|---:|
| branch_stress | 0.8783 | 0.0109 |
| coremark_iter1 | 1.0340 | 0.0129 |
| coremark_iter10 | 1.0311 | 0.0128 |
| load_use_stress | 0.6972 | 0.0087 |
| m_ext_stress | 1.2817 | 0.0159 |
| raw_stress | 1.1691 | 0.0145 |

## Campaña física por programa y semilla

Observaciones aceptadas: 50/50.

| Programa | Mono. (s) | Seg. (s) | Reloj de empate seg./mono. | Acel. a 40/50 MHz | Acel. a Fmax |
|---|---:|---:|---:|---:|---:|
| Dependencias | 2.8725e-05 | 2.59e-05 | 1.1271 | 1.1091 ± 0.0000 | 1.1700 ± 0.0548 |
| Carga y uso | 2.815e-05 | 4.256e-05 | 1.8899 | 0.6614 ± 0.0000 | 0.6978 ± 0.0327 |
| Saltos | 0.000100125 | 0.00012016 | 1.5001 | 0.8333 ± 0.0000 | 0.8791 ± 0.0412 |
| Extensión M | 2.94e-05 | 2.418e-05 | 1.0281 | 1.2159 ± 0.0000 | 1.2827 ± 0.0601 |
| CoreMark (2000) | 15.690322 | 16.046395 | 1.2784 | 0.9778 ± 0.0000 | 1.0307 ± 0.0128 |

CoreMark a 40/50 MHz. El resultado queda por debajo del umbral de ventaja segmentada.

La dispersión corresponde a cinco semillas. El tiempo nominal se deriva de los contadores de la placa y la proyección a Fmax usa el informe del bitstream del mismo programa.
Los CSV physical_observations.csv y physical_seed_pairs.csv conservan los datos por semilla.

## Evidencia pendiente

Sin incidencias detectadas por estas comprobaciones.

## Archivos

- `results/`: datos y resúmenes usados en este informe.
- `thesis/tables/`: tablas LaTeX.
- `thesis/figures/diagrams/`: figuras pgfplots y fuentes standalone.
- `manifest.json`: hashes de entradas y salidas.

Los capítulos y PDF de ProyectoGrado requieren incorporar estos archivos; este comando conserva el documento existente.
