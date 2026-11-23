# Resultados de la campaña

Estado: **diagnóstico; evidencia incompleta o histórica**.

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

## CoreMark en FPGA

El método crc-gated-t0-v1 registra el resultado de las comprobaciones CRC mediante x5/t0 tras finalizar; no captura los CRC individuales ni valida el temporizador interno de CoreMark.

| Arquitectura | Ciclos | Instrucciones | Resultado CRC acreditado |
|---|---:|---:|---|
| single_cycle | 627612883 | 627612849 | Pendiente o inválido |
| pipeline | 802319745 | 627612849 | Pendiente o inválido |

## Evidencia pendiente

- single_cycle: physical CoreMark CRC evidence missing or invalid (physical source provenance missing or stale)
- pipeline: physical CoreMark CRC evidence missing or invalid (physical source provenance missing or stale)
- single_cycle/raw_stress: 0/5 independently compiled and physically verified seeds
- single_cycle/branch_stress: 0/5 independently compiled and physically verified seeds
- single_cycle/load_use_stress: 0/5 independently compiled and physically verified seeds
- single_cycle/m_ext_stress: 0/5 independently compiled and physically verified seeds
- single_cycle/coremark: 0/5 independently compiled and physically verified seeds
- pipeline/raw_stress: 0/5 independently compiled and physically verified seeds
- pipeline/branch_stress: 0/5 independently compiled and physically verified seeds
- pipeline/load_use_stress: 0/5 independently compiled and physically verified seeds
- pipeline/m_ext_stress: 0/5 independently compiled and physically verified seeds
- pipeline/coremark: 0/5 independently compiled and physically verified seeds

## Archivos

- `results/`: datos y resúmenes usados en este informe.
- `thesis/tables/`: tablas LaTeX.
- `thesis/figures/diagrams/`: figuras pgfplots y fuentes standalone.
- `manifest.json`: hashes de entradas y salidas.

Los capítulos y PDF de ProyectoGrado requieren incorporar estos archivos; este comando conserva el documento existente.
