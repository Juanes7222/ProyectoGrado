# Resultados de la campaña

Estado: evidencia de entrada comprobada para este informe.

Las frecuencias de síntesis producen proyecciones de rendimiento. Las aprobaciones de wrappers incluyen limitaciones de modo máquina; no acreditan conformidad ISA completa.

## Verificación

| Arquitectura | Aprobadas | Fallos/errores | Total |
|---|---:|---:|---:|
| single_cycle | 162 | 0 | 162 |
| pipeline | 88 | 0 | 88 |

## Síntesis por réplicas

| Arquitectura | Réplicas con Fmax | Fmax media (MHz) | ALM media |
|---|---:|---:|---:|
| single_cycle | 5 | 48.24 | 3833.40 |
| pipeline | 5 | 63.89 | 4511.40 |

## Comparación temporal proyectada

Media de cocientes de duración pareados por semilla; la dispersión es descriptiva.

| Programa | Speedup temporal medio | Desviación muestral |
|---|---:|---:|
| branch_stress | 0.8836 | 0.0359 |
| coremark_iter1 | 1.0402 | 0.0422 |
| coremark_iter10 | 1.0372 | 0.0421 |
| load_use_stress | 0.7013 | 0.0285 |
| m_ext_stress | 1.2893 | 0.0523 |
| raw_stress | 1.1760 | 0.0477 |

## CoreMark en FPGA

El método crc-gated-t0-v1 registra el resultado de las comprobaciones CRC mediante x5/t0 tras finalizar; no captura los CRC individuales ni valida el temporizador interno de CoreMark.

| Arquitectura | Ciclos | Instrucciones | Resultado CRC acreditado |
|---|---:|---:|---|
| single_cycle | 627612883 | 627612849 | Sí (x5/t0) |
| pipeline | 802319745 | 627612849 | Sí (x5/t0) |

## Evidencia pendiente

Sin incidencias detectadas por estas comprobaciones.

## Archivos

- `results/`: datos y resúmenes usados en este informe.
- `thesis/tables/`: tablas LaTeX.
- `thesis/figures/diagrams/`: figuras pgfplots y fuentes standalone.
- `manifest.json`: hashes de entradas y salidas.

Los capítulos y PDF de ProyectoGrado requieren incorporar estos archivos; este comando conserva el documento existente.
