|     |     | Universidad | Tecnológica |     | de Pereira |     |     |
| --- | --- | ----------- | ----------- | --- | ---------- | --- | --- |
Facultad de Ingenierías
|            | Programa | de Ingeniería | de         | Sistemas | y Computación |         |     |
| ---------- | -------- | ------------- | ---------- | -------- | ------------- | ------- | --- |
| Procesador |          | RISC-V        | segmentado |          |               | RV32IM  | con |
| módulo     | de       | visualización |            | de       | estados       | en FPGA |     |
DE1-SoC
ANTEPROYECTO
|     |     |              | Presentado | por: |         |     |     |
| --- | --- | ------------ | ---------- | ---- | ------- | --- | --- |
|     |     | Juan Esteban | Cardona    |      | Blandón |     |     |
Código: 1113858851
Pereira, Colombia
|     |     | 7   | de abril | de 2026 |     |     |     |
| --- | --- | --- | -------- | ------- | --- | --- | --- |

Índice
| 1. Abstract      |              | 4   |
| ---------------- | ------------ | --- |
| 2. Resumen       |              | 5   |
| 3. Introducción  |              | 6   |
| 4. Planteamiento | del Problema | 7   |
4.1. Descripción del problema . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
4.2. Formulación del problema . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
4.3. Antecedentes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
4.4. Causas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
4.5. Definición del problema . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
4.6. Consecuencias . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
| 5. Justificación |     | 14  |
| ---------------- | --- | --- |
5.1. Justificación científica y tecnológica . . . . . . . . . . . . . . . . . . . . . . . 14
5.2. Justificación educativa y social . . . . . . . . . . . . . . . . . . . . . . . . . . 14
5.3. Justificación Técnica . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
| 6. Objetivos |     | 15  |
| ------------ | --- | --- |
6.1. Objetivo General . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
6.2. Objetivos Específicos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
| 7. Metodología |     | 16  |
| -------------- | --- | --- |
7.1. Marco metodológico . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
7.1.1. Descripción de tratamientos . . . . . . . . . . . . . . . . . . . . . . . 16
7.1.2. Unidad experimental . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
7.1.3. Número de unidades y respaldo estadístico . . . . . . . . . . . . . . . 16
7.1.4. Diseño experimental y asignación . . . . . . . . . . . . . . . . . . . . 17
7.1.5. Procedimiento y registro de información . . . . . . . . . . . . . . . . 17
7.1.6. Variables de respuesta e independientes . . . . . . . . . . . . . . . . . 18
7.1.7. Criterios para suspensión o replanteamiento del proyecto . . . . . . . 19
7.1.8. Análisis y evaluación de la hipótesis . . . . . . . . . . . . . . . . . . . 20
7.1.9. Evaluación de la hipótesis de trabajo . . . . . . . . . . . . . . . . . . 20
7.2. Hipótesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
7.3. Actividades . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
1

8. Aportes 24
9. Marco referencial 25
9.1. Marco teórico . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25
9.1.1. Arquitectura de Computadores y Pipeline . . . . . . . . . . . . . . . 25
9.1.2. Diseño Digital y Arquitectura RISC-V . . . . . . . . . . . . . . . . . 25
9.1.3. Especificación oficial RISC-V . . . . . . . . . . . . . . . . . . . . . . 26
9.1.4. Métricas de rendimiento en arquitectura de computadores . . . . . . 26
9.1.5. Síntesis en FPGA y análisis de timing . . . . . . . . . . . . . . . . . 27
9.2. Estado del arte . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
9.2.1. Introducción . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
9.2.2. Implementaciones monociclo de RV32I/RV32IM en FPGA . . . . . . 28
9.2.3. Procesador RV32I monociclo sobre FPGA Intel . . . . . . . . . . . . 29
9.2.4. Procesador RV32I monociclo con verificación por suite oficial . . . . . 29
9.2.5. Síntesis comparativa de implementaciones monociclo . . . . . . . . . 30
9.2.6. Implementaciones pipeline de RV32I/RV32IM en FPGA . . . . . . . 30
9.2.7. Pipeline RV32I optimizado con técnicas avanzadas de resolución de
hazards . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
9.2.8. Catálogo y evaluación in-hardware de cores RISC-V open-source . . . 31
9.2.9. Síntesis comparativa de implementaciones pipeline . . . . . . . . . . . 32
9.2.10. Técnicas de resolución de hazards en arquitecturas pipeline . . . . . . 33
9.2.11. Estudios comparativos multi-arquitectura . . . . . . . . . . . . . . . . 34
9.2.12. Metodologías de verificación funcional . . . . . . . . . . . . . . . . . . 35
9.2.13. CoreMark como benchmark estándar para procesadores embebidos . . 35
9.2.14. Identificación de la brecha en la literatura . . . . . . . . . . . . . . . 36
9.2.15. Conclusiones del estado del arte . . . . . . . . . . . . . . . . . . . . . 37
10.Marco conceptual 39
10.1.Arquitectura de computadores . . . . . . . . . . . . . . . . . . . . . . . . . . 39
10.2.Instruction Set Architecture (ISA) . . . . . . . . . . . . . . . . . . . . . . . . 39
10.3.RISC-V y extensión M (RV32IM) . . . . . . . . . . . . . . . . . . . . . . . . 40
10.3.1. RISC-V como arquitectura abierta . . . . . . . . . . . . . . . . . . . 40
10.3.2. Configuración RV32IM empleada en el proyecto . . . . . . . . . . . . 40
10.4.Pipeline de procesadores . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
10.4.1. Definición y etapas . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
10.4.2. Ecuación de rendimiento y comparación monociclo vs. pipeline . . . . 41
10.5.Hazards en pipelines de procesadores . . . . . . . . . . . . . . . . . . . . . . 42
2

10.5.1. Tipos de hazards . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42
10.5.2. Impacto de los hazards en el CPI . . . . . . . . . . . . . . . . . . . . 43
10.5.3. Field-Programmable Gate Array (FPGA) . . . . . . . . . . . . . . . 44
10.5.4. Componentes FPGA relevantes . . . . . . . . . . . . . . . . . . . . . 44
10.5.5. FPGA DE1-SoC (Cyclone V 5CSEMA5F31C6) . . . . . . . . . . . . 44
10.6.SystemVerilog y diseño RTL . . . . . . . . . . . . . . . . . . . . . . . . . . . 45
10.6.1. Nivel RTL . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 45
10.6.2. Proceso de síntesis sobre FPGA . . . . . . . . . . . . . . . . . . . . . 45
10.7.Verificación funcional y suites de prueba . . . . . . . . . . . . . . . . . . . . 46
10.7.1. riscv-tests como suite de conformidad . . . . . . . . . . . . . . . . . . 46
11.Presupuesto 47
3

1. Abstract
Pipelining is the predominant microarchitectural technique for increasing processor th-
roughputinRISCdesignsbyoverlappingtheexecutionofmultipleinstructions.Althoughthe
literature reports numerous implementations of RV32IM processors on FPGAs, both single-
cycle and five-stage pipelined, existing studies typically evaluate only one microarchitecture
or rely on heterogeneous platforms and measurement protocols, leaving a gap in directly
comparable, reproducible empirical evidence that contrasts both variants of the same core
under controlled conditions. This project addresses that gap by designing and implementing
in SystemVerilog a RISC-V RV32IM processor in two microarchitectures, single-cycle and
five-stage pipeline with data and control hazard resolution, on the Intel Cyclone V DE1-SoC
FPGA. Functional correctness of both implementations is verified using the riscv-tests suite
and cocotb-based testbenches covering the full RV32IM instruction set. Through homoge-
neous synthesis runs with Intel Quartus Prime and a unified measurement protocol, the two
designs are experimentally compared across maximum operating frequency, effective CPI,
throughput, and utilization of logic elements, memory blocks, and DSP blocks. An addi-
tional contribution is a pipeline state visualization module integrated into the same board,
designed as a teaching aid for computer architecture courses. The pipelined microarchitectu-
re is expected to achieve higher throughput than its single-cycle counterpart by sustaining
a higher clock frequency, even accounting for the CPI penalty introduced by hazards. The
results will provide quantitative, replicable evidence on the real design trade-offs between
both microarchitectures on a mid-range FPGA platform widely used in educational settings.
Keywords: RISC-V, RV32IM, pipeline, single-cycle, FPGA, DE1-SoC, SystemVerilog,
hazards, functional verification, performance.
4

2. Resumen
La segmentación o pipelining es la técnica microarquitectural predominante para aumen-
tar el throughput de procesadores RISC mediante la superposición temporal de instrucciones.
Aunque la literatura recoge numerosas implementaciones de procesadores RISC-V RV32IM
en FPGA, tanto monociclo como con pipeline de cinco etapas, los estudios existentes evalúan
en su mayoría una única microarquitectura o emplean plataformas y protocolos de medición
heterogéneos, de modo que no existe evidencia empírica directa y reproducible que contras-
te ambas variantes del mismo núcleo bajo condiciones controladas. Este proyecto aborda
esa brecha mediante el diseño e implementación en SystemVerilog de un procesador RISC-
V RV32IM en dos microarquitecturas, monociclo y pipeline de cinco etapas con resolución
de hazards de datos y control, sobre la FPGA Intel Cyclone V DE1-SoC. La verificación
funcional de ambas implementaciones se realiza mediante la suite riscv-tests y testbenches
desarrollados con cocotb, cubriendo el conjunto de instrucciones RV32IM completo. A par-
tir de síntesis homogéneas con Intel Quartus Prime y un protocolo de medición unificado,
se comparan experimentalmente la frecuencia máxima, el CPI efectivo, el throughput y la
utilización de recursos lógicos, memoria y bloques DSP. Adicionalmente, se desarrolla un
módulo de visualización de los estados internos del pipeline integrable en la misma tarjeta,
concebido como herramienta de apoyo docente para cursos de arquitectura de computadores.
Se espera que la microarquitectura segmentada alcance un throughput superior al del diseño
monociclo equivalente gracias a una frecuencia de operación más alta, a pesar del incremento
en CPI efectivo introducido por los hazards. Los resultados obtenidos constituirán evidencia
cuantitativa y replicable sobre los trade-offs reales entre ambas microarquitecturas en una
plataforma FPGA de capacidad media ampliamente utilizada en entornos educativos.
Palabras clave: RISC-V, RV32IM, pipeline, monociclo, FPGA, DE1-SoC, SystemVeri-
log, hazards, verificación funcional, rendimiento.
5

3. Introducción
La literatura reciente recoge numerosas implementaciones de procesadores RISC-V RV32I
yRV32IMenFPGAs,tantoenvariantesdecicloúnicocomoconpipelinedecincoetapas,con
resultados de frecuencia máxima, CPI y rendimiento en benchmarks debidamente cuantifica-
dos. Sin embargo, la mayoría de estos trabajos evalúan únicamente una de las arquitecturas o
utilizan plataformas y metodologías heterogéneas, de modo que no existe evidencia empírica
directa que compare, bajo condiciones experimentales controladas, un procesador RV32IM
monociclo y su variante segmentada implementados en la misma FPGA.
El presente proyecto aborda esta brecha mediante el diseño e implementación en System-
Verilog de un procesador RISC-V RV32IM en dos microarquitecturas alternativas (monociclo
y pipeline de cinco etapas) sobre la tarjeta DE1-SoC, incorporando técnicas de resolución de
hazards de datos y de control y utilizando suites de prueba estandarizadas y un modelo de
referencia funcional para garantizar la corrección respecto a la especificación de la ISA. A
partir de estas implementaciones se realiza una comparación experimental cuantitativa que
incluye métricas como frecuencia máxima, CPI efectivo, throughput y rendimiento por MHz,
así como la utilización de recursos lógicos y bloques DSP de la FPGA.
El objetivo general del trabajo es determinar, en un entorno educativo concreto, en qué
medidalamicroarquitecturapipelineRV32IMimplementadaenFPGAmejoraelrendimiento
frente a un procesador monociclo equivalente y cuál es el coste asociado en términos de área
y complejidad. De forma más específica, se plantean metas como la especificación modular de
ambas microarquitecturas en SystemVerilog, la verificación funcional exhaustiva del conjunto
de instrucciones RV32IM y la definición de un protocolo de medición homogéneo que permita
comparar de manera rigurosa y reproducible los trade-offs reales entre las dos arquitecturas
estudiadas.
6

4. Planteamiento del Problema
4.1. Descripción del problema
La segmentación es la metodología común para mejorar el throughput de los procesadores
al superponer la ejecución de instrucciones y facilitar ciclos de reloj más reducidos (Patterson
& Hennessy, 2017). Sin embargo, en aplicaciones reales, la ganancia teórica puede estar
influenciada por hazards de control y de datos, así como por la latencia de operaciones
complejas (extensión M) y el costo adicional de la lógica para la resolución de hazards,
lo que incrementa el CPI efectivo y utiliza recursos de la FPGA (Chu, 2011; Waterman &
Asanović, 2019). Hay una falta de investigaciones experimentales consistentes que contrasten,
en la misma plataforma FPGA y utilizando el mismo protocolo de medición, un núcleo
RV32IM realizado tanto en su versión de ciclo único como en pipeline de cinco etapas. Sin
esa comparación controlada, no existe evidencia replicable para determinar si, en FPGAs de
capacidadmedia(porejemplo.DE1-SoC),lacomplejidadextradelpipelinecompensaelcoste
en términos de eficiencia, superficie y energía. Para abordar esa brecha, esta investigación
ejecutará ambas microarquitecturas en la DE1-SoC, evaluará Fmax tras place-and-route, CPI
en hardware y verificará la corrección funcional a través de riscv-tests complementados con
unapantalladevisualizaciónqueposibilitarálainspeccióncicloacicloderegistrosinteretapa
y señales de hazard.
4.2. Formulación del problema
Pregunta principal: ¿La implementación de una microarquitectura RISC-V RV32IM seg-
mentada en cinco etapas sobre FPGA mejora el rendimiento, en términos de throughput y
frecuencia, frente a un procesador monociclo equivalente, manteniendo la corrección funcio-
nal?
4.3. Antecedentes
La técnica de segmentación o pipelining se consolidó desde la década de 1960 como me-
canismo esencial para aumentar el throughput de procesadores mediante la superposición de
la ejecución de instrucciones (etapas IF, ID, EX, MEM, WB) y sigue siendo la estrategia
predominante en diseños RISC educativos y comerciales (Patterson & Hennessy, 2017). Sin
embargo, investigaciones clásicas y contemporáneas han mostrado que el beneficio teórico
del pipeline depende fuertemente de las dependencias entre instrucciones (hazards) y de las
técnicas de mitigación aplicadas; sin una estrategia efectiva de forwarding, stalling y gestión
7

de saltos, el CPI efectivo puede aumentar notablemente, reduciendo el speed-up práctico del
pipeline (Smith & Pleszkun, 1988; Wall, 1991).
RISC-V, una ISA abierta y modular desarrollada en Berkeley, ha impulsado una ola de
implementaciones académicas y experimentales en FPGA por su accesibilidad y flexibilidad
para extender la ISA (Waterman & Asanović, 2019). La configuración RV32IM es de parti-
cular interés en aplicaciones embebidas que requieren operaciones aritméticas aceleradas por
hardware; sin embargo, la inclusión de instrucciones M introduce latencias y caminos críticos
que afectan de manera distinta a arquitecturas monociclo y pipeline.
Las FPGAs constituyen una plataforma para prototipado y verificación in-hardware de
microarquitecturas debido a su reconfigurabilidad y tiempos de iteración acortados (Chu,
2011). En la literatura reciente se han reportado implementaciones RISC-V tanto monociclo
como pipelined en distintas familias de FPGA, con resultados muy variables en Fmax, CPI
y CoreMark/MHz (Heinz et al., 2019; NRP, 2024). No obstante, la mayoría de los estudios
presentan una de estas tres limitaciones:
1. Implementaciones aisladas (solo monociclo o solo pipeline)
2. Empleo de diferentes plataformas FPGA (Xilinx vs. Intel/Altera)
3. Evaluaciónconprotocolosexperimentalesnohomogéneosqueimpidenunacomparación
directa.
Por tanto, en la literatura revisada se identifica una brecha: no existen, en fuentes ac-
cesibles, estudios que implementen ambas microarquitecturas del mismo núcleo RV32IM,
sintetizadas en la misma plataforma FPGA, evaluadas con el mismo flujo de síntesis, como lo
es Quartus Prime, las mismas suites de verificación, como riscv-tests, y protocolos de medida
comparables. Sin esta comparación controlada, falta evidencia empírica reproducible para
decidir si, en FPGAs de capacidad moderada, el overhead del pipeline compensa el potencial
aumento de frecuencia y throughput.
4.4. Causas
La ausencia de comparaciones experimentales controladas entre arquitecturas monociclo
y pipeline de procesadores RISC-V RV32IM implementados en la misma plataforma FPGA
no es accidental, sino resultado de múltiples factores técnicos, metodológicos y prácticos
que dificultan la realización de este tipo de estudios. A continuación se analizan las causas
principales que han perpetuado esta brecha en la literatura científica.
8

1. La implementación de un procesador funcional completo en FPGA requiere un esfuerzo
de desarrollo significativo que incluye diseño RTL, verificación funcional, síntesis, opti-
mización de timing, y depuración iterativa (Chu, 2011). Cada arquitectura (monociclo
y pipeline) presenta desafíos técnicos específicos que multiplican el tiempo de desarrollo
total.
Para arquitecturas monociclo, aunque conceptualmente más simples, el diseño debe
manejar un camino de datos extenso donde todas las etapas (fetch, decode, execute,
memory, writeback) operan secuencialmente en un único ciclo largo. Esto resulta en ca-
minos críticos combinacionales extensos que complican el análisis de timing y requieren
optimización cuidadosa para alcanzar frecuencias razonables (Harris & Harris, 2021).
La unidad de control debe generar todas las señales necesarias basándose únicamente
en el opcode de la instrucción actual, requiriendo lógica decodificadora completa en un
solo bloque.
Para arquitecturas pipeline, la complejidad aumenta significativamente debido a la
| necesidad de | implementar: |         |        |         |          |         |
| ------------ | ------------ | ------- | ------ | ------- | -------- | ------- |
| Registros    | interetapa   | (IF/ID, | ID/EX, | EX/MEM, | MEM/WB): | diseño, |
manejo de enable/flush signals, propagación correcta de señales de control a través
| de las etapas | (Harris      | & Harris, | 2021)    |                |              |     |
| ------------- | ------------ | --------- | -------- | -------------- | ------------ | --- |
|               |              |           | lógica   | que identifica | dependencias | RAW |
| Unidad        | de detección | de        | hazards: |                |              |     |
(Read-After-Write) entre instrucciones en diferentes etapas del pipeline, compa-
rando registros fuente de instrucción en ID con registros destino de instrucciones
en EX, MEM y WB. Esta unidad debe operar en el camino crítico y puede afectar
| la frecuencia | máxima | alcanzable | (Patterson | & Hennessy, | 2017). |     |
| ------------- | ------ | ---------- | ---------- | ----------- | ------ | --- |
Unidad de forwarding: multiplexores adicionales en la entrada de la ALU que
permitenredireccionardatosdesdeetapasMEM/WBdirectamenteaEX,evitando
stalls innecesarios. Esto requiere 4-8 paths de forwarding con lógica de selección
| compleja | (Mnaaoui et | al., 2018). |     |     |     |     |
| -------- | ----------- | ----------- | --- | --- | --- | --- |
Lógica de control de stalling: capacidad de detener selectivamente etapas del pipe-
line insertando burbujas (NOPs) cuando hazards inevitables (load-use) son detec-
tados, manteniendo coherencia del estado del procesador (Patterson & Hennessy,
2017).
Manejo de branches: detección temprana de saltos en etapa ID o EX, cálculo de
direccióndesalto,lógicadeflushdelpipelinecuandobranchestaken(descartando
9

instrucciones incorrectamente fetched), y opcionalmente, branch prediction con
tablas de historia y actualización dinámica (Patterson & Hennessy, 2017).
2. Para que una comparación entre arquitecturas monociclo y pipeline sea científicamente
válida, es imperativo garantizar que ambas implementaciones ejecutan exactamente la
misma ISA con corrección funcional idéntica. Esto requiere verificación exhaustiva que
consume tiempo y recursos significativos.
LaverificacióndeconformidadfuncionalenprocesadoresRISC-Vsuelebasarseensuites
oficiales como riscv-tests y riscv-compliance, que proporcionan colecciones de pruebas
dirigidas para distintos subconjuntos de la ISA. En particular, los conjuntos de pruebas
para RV32I y RV32IM incluyen varias decenas de programas enfocados por instrucción
y por categoría (por ejemplo, rv32ui para instrucciones enteras básicas y rv32um para
operaciones de multiplicación y división), cubriendo instrucciones individuales, casos
límite como overflow aritmético o división por cero, y patrones de dependencias entre
instrucciones consecutivas. Ejecutar y validar estas suites para cada microarquitectura
requiereinstrumentarelprocesadorparacargaryejecutarcadatest,recogerelresultado
de salida esperado y confirmar automáticamente la ausencia de fallos, lo que convierte
la verificación en una fase sustancial del esfuerzo total de desarrollo.
Infraestructura de testbench: código SystemVerilog/Verilog que carga programas
de prueba en la memoria de instrucciones, ejecuta el procesador, captura el estado
final (registros y memoria) y lo compara contra valores esperados para determinar
si el comportamiento es correcto.
Debugging iterativo: cuando una prueba falla, es necesario identificar la causa raíz
en el código RTL, corregir, volver a sintetizar si corresponde y reejecutar los tests.
En microarquitecturas pipeline, los errores relacionados con hazards de datos o de
control suelen ser especialmente difíciles de detectar porque dependen de patrones
de dependencias entre instrucciones y de condiciones de carrera temporales, por
lo que pueden manifestarse solo bajo secuencias específicas de ejecución. Este tipo
de bugs se considera en la práctica uno de los desafíos más complejos en el ciclo
de verificación de procesadores pipeline.
Validación de equivalencia: después de pasar suites como riscv-tests de manera
individual, es necesario comprobar que las dos microarquitecturas den resultados
exactamente coincidentes (bit a bit) para programas más complejos, no solo que
ambas sean funcionalmente correctas en forma aislada. Esto implica ejecutar las
mismas cargas de trabajo sobre ambos diseños, capturar los estados finales rele-
vantes (registros, memoria) y compararlos de forma sistemática. En la práctica,
10

diferentes reportes de la industria y de la comunidad RISC-V coinciden en que
la verificación funcional y la depuración de procesadores consumen una fracción
muysignificativadelesfuerzototaldedesarrollodebidoalanecesidaddecombinar
pruebas dirigidas, suites de conformidad, generación de tests aleatorios y, cada vez
más, herramientas de verificación formal como riscv-formal. Dado que gran parte
de este esfuerzo debe repetirse para cada variante de microarquitectura, imple-
mentar y verificar simultáneamente una versión monociclo y una versión pipeline
tiende a incrementar sustancialmente la carga total de verificación.
3. La comunidad de investigación en arquitectura de computadores implementa diseños
RISC-V en una diversidad de plataformas FPGA de diferentes fabricantes y genera-
ciones tecnológicas, cada una con características arquitecturales distintivas que afectan
profundamente el rendimiento sintetizado.
Diferencias entre familias FPGA:
Arquitectura de LUTs: dispositivos Xilinx de la familia 7-series utilizan bloques
lógicos basados en LUTs de 6 entradas integradas en CLBs, mientras que disposi-
tivos Intel/Altera como Cyclone V emplean módulos lógicos adaptativos (ALMs)
que agrupan dos LUTs fracturables con hasta 8 entradas compartidas, además
de lógica adicional de suma, multiplexores y flip-flops. Estas diferencias en la or-
ganización interna influyen en cómo las funciones lógicas complejas se mapean
a recursos físicos y, en consecuencia, en el retardo de los caminos críticos y la
utilización de recursos reportada por las herramientas de síntesis (Percey, 2007).
Block RAM: La arquitectura interna de memoria también difiere significativamen-
te; los dispositivos Cyclone V de Intel proporcionan bloques M10K de 10 Kbits
y MLABs más pequeños, mientras que las familias equivalentes de Xilinx ofrecen
bloques BRAM configurables de 18 o 36 Kbits. Estas diferencias en capacidad
nativa, latencia de acceso y modos de operación afectan directamente la eficiencia
con la que se implementan componentes críticos del procesador, tales como las
memorias de instrucción y datos, o el banco de registros (Intel Corporation, 2016;
Xilinx, 2020)
DSP blocks: Los dispositivos Cyclone V de Intel incorporan bloques DSP de
precisión variable que permiten implementar multiplicadores de 18x18, 27x27 y
configuraciones derivadas, mientras que las FPGAs Xilinx 7-series integran slices
DSP48E1 con un multiplicador típico de 25x18 bits junto con pre-adders y acu-
muladores de 48 bits. Estas diferencias en la arquitectura interna de los bloques
11

DSP y en su modo de integración con la lógica de la FPGA influyen directamente
en cómo se implementa la extensión M de RISC-V, pudiendo favorecer una u otra
familia según el tamaño de operandos, el grado de pipeline interno y el estilo de
datapath empleado (Intel Corporation, 2018; Xilinx, 2014).
Herramientas de síntesis: Las cadenas de herramientas empleadas utilizan algorit-
mos de optimización, estrategias de mapeo tecnológico, ubicación y enrutamiento
y análisis de temporización estática distintos. Estas variaciones metodológicas en
el flujo CAD implican que un mismo código RTL sintetizado para FPGAs equi-
valentes en capacidad lógica puede generar frecuencias máximas y reportes de
utilización de recursos que no son directamente comparables, añadiendo una capa
de incertidumbre al comparar resultados de diferentes plataformas (Heinz et al.,
2019; Murray et al., 2020).
4. A diferencia de los procesadores comerciales, donde benchmarks como SPEC CPU,
CoreMark y Dhrystone cuentan con protocolos de ejecución, reporte y validación es-
trictamente definidos por consorcios y organizaciones como EEMBC y SPEC (EEMBC,
2009), la comunidad de implementaciones RISC-V en FPGA carece de estándares am-
pliamente adoptados para la medición y el reporte de rendimiento.
Problemas específicos identificados en la literatura:
Variabilidad en configuración de benchmarks: Diferentes estudios que evalúan pro-
cesadores RISC-V en FPGA ejecutan CoreMark con configuraciones heterogéneas,
por ejemplo, variando el tiempo total de ejecución, las opciones del compilador o
incluso la forma de reportar el resultado, lo que dificulta la comparación direc-
ta entre implementaciones. Heinz et al. (2019) muestran que parámetros como la
configuración del compilador y de la plataforma tienen un impacto notable en los
resultados de CoreMark para distintos softcores RISC-V, reforzando la necesidad
de protocolos más homogéneos de medición.
Falta de normalización: En muchos trabajos sobre implementaciones RISC-V en
FPGA se reporta el resultado de CoreMark como un valor absoluto (por ejemplo,
“2500 CoreMarks”) sin normalizar por la frecuencia de operación, lo que hace in-
válida la comparación directa entre diseños que corren a distintas frecuencias. La
métrica recomendada en la documentación de CoreMark es precisamente Core-
Mark/MHz, que se obtiene dividiendo el score por la frecuencia de reloj y permite
comparar de forma más justa la eficiencia arquitectural entre procesadores con
pipelines o tecnologías distintas, al reducir el efecto de la frecuencia de reloj sobre
el resultado (Analog Devices, 2023; Arm Limited, 2022; EEMBC, 2009).
12

Ausencia de análisis estadístico: En la mayoría de los trabajos sobre implemen-
taciones de procesadores RISC-V en FPGA los benchmarks se ejecutan una sola
vez y se reporta un único valor de rendimiento sin incluir múltiples ejecuciones ni
estadísticas descriptivas como media y desviación estándar. Este enfoque ignora
la variabilidad introducida por factores como diferencias entre compilaciones, con-
diciones de temperatura en la FPGA o pequeñas variaciones en el flujo de síntesis
y place-and-route, lo que reduce la confiabilidad de las conclusiones extraídas a
partir de un único dato puntual.
4.5. Definición del problema
Aunque existen múltiples implementaciones RISC-V en FPGA, los estudios previos no
ofrecen comparaciones directas ni homogéneas entre una arquitectura monociclo y una ar-
quitectura pipeline de cinco etapas para un procesador RV32IM en la misma plataforma
FPGA. Esta falta de evidencia comparable dificulta establecer con claridad si la microarqui-
tectura pipeline realmente proporciona ventajas de rendimiento frente a un diseño monociclo
equivalente bajo condiciones controladas.
4.6. Consecuencias
La ausencia de protocolos estandarizados de comparación limita la posibilidad de inte-
grar resultados provenientes de distintos estudios. Cada trabajo aporta datos parciales que
no pueden relacionarse adecuadamente con implementaciones similares, lo que impide cons-
truir conclusiones sólidas sobre los trade-offs reales entre monociclo y pipeline. Cuando las
mediciones de rendimiento, utilización de recursos o CPI se realizan con metodologías dife-
rentes, los resultados no son replicables ni comparables por otros investigadores. Esto afecta
la confiabilidad científica y dificulta la validación independiente de hallazgos.
13

5. Justificación
5.1. Justificación científica y tecnológica
La arquitectura RISC-V se ha consolidado como un referente en investigación y desarrollo
debido a que es abierta, modular y extensible, lo que ha motivado numerosas implementa-
ciones en FPGA orientadas a explorar rendimiento y eficiencia en sistemas embebidos. En
este contexto, realizar una comparación experimental controlada entre una microarquitectu-
ra RV32IM monociclo y una microarquitectura RV32IM segmentada en cinco etapas, ambas
implementadas sobre la misma FPGA Cyclone V y bajo un protocolo homogéneo de síntesis,
verificación y medición, permite contrastar las predicciones teóricas sobre throughput y fre-
cuencia con resultados obtenidos en hardware real. Esto aporta evidencia objetiva sobre los
trade-offs de diseño entre simplicidad microarquitectural y complejidad del pipeline, contri-
buyendo a reducir el vacío existente en la literatura respecto a comparaciones directas para
un mismo procesador y plataforma.
5.2. Justificación educativa y social
DesarrollarunprocesadorRISC-VRV32IMcompletoenlatarjetaDE1-SoCimplicaabor-
dar restricciones reales de recursos lógicos, bloques de memoria, bloques DSP y márgenes de
temporización propios de la FPGA Cyclone V, así como las limitaciones de las herramientas
de síntesis y place-and-route. El proyecto permite cuantificar, en un entorno representativo
de laboratorio, el impacto de pasar de una arquitectura monociclo a una segmentada sobre
la frecuencia máxima alcanzable, el CPI efectivo, el throughput y la utilización de recursos,
aportando datos sobre la viabilidad y el desempeño real de procesadores RV32IM en este ti-
po de plataformas. Estos resultados pueden servir como referencia práctica para diseñadores
e investigadores que deban decidir entre implementar procesadores monociclo o pipeline en
FPGAs de capacidad similar.
5.3. Justificación Técnica
Aunque el objetivo principal del estudio es técnico y se centra en la comparación de rendi-
miento, el procesador resultante y la consola de visualización de estados internos constituyen
un recurso potencialmente valioso para la formación en arquitectura de computadores. La
posibilidad de observar el flujo de instrucciones a través de las etapas del pipeline, las señales
de control y la resolución de hazards ofrece una herramienta de apoyo para la docencia y la
experimentación en cursos de sistemas digitales y procesadores, facilitando la conexión entre
la teoría y el comportamiento observable en hardware reconfigurable
14

6. Objetivos
| 6.1. Objetivo | General |     |     |     |
| ------------- | ------- | --- | --- | --- |
Determinar en qué medida la microarquitectura RISC-V RV32IM segmentada en cinco
etapas mejora el rendimiento respecto a su equivalente monociclo, bajo condiciones experi-
| mentales controladas | sobre la    | FPGA Cyclone | V DE1-SoC. |     |
| -------------------- | ----------- | ------------ | ---------- | --- |
| 6.2. Objetivos       | Específicos |              |            |     |
1. Desarrollar en SystemVerilog las microarquitecturas RV32IM monociclo y pipeline de
| cinco etapas | con resolución | de hazards | de datos | y control. |
| ------------ | -------------- | ---------- | -------- | ---------- |
2. Verificar la corrección funcional de ambas implementaciones mediante la suite riscv-
tests y testbenches cocotb, cubriendo el conjunto RV32IM completo.
3. Comparar experimentalmente ambas microarquitecturas midiendo frecuencia máxima,
CPI efectivo, throughput y utilización de recursos sobre la DE1-SoC.
4. DesarrollarunmódulodevisualizacióndelosestadosinternosdelpipelinesobrelaDE1-
SoC como contribución al uso docente en el curso de arquitectura de computadores.
15

7. Metodología
| 7.1.   | Marco       | metodológico    |     |     |
| ------ | ----------- | --------------- | --- | --- |
| 7.1.1. | Descripción | de tratamientos |     |     |
En este estudio se comparan experimentalmente dos variantes de un mismo procesador
RISC-V:
Tratamiento 1: microarquitectura RV32IM monociclo, que ejecuta cada instrucción
| en  | un único | ciclo de reloj. |     |     |
| --- | -------- | --------------- | --- | --- |
2: microarquitectura RV32IM segmentada en cinco etapas (IF, ID, EX,
Tratamiento
MEM, WB), con resolución explícita de hazards de datos y control.
Ambas versiones se diseñan en SystemVerilog, se sintetizan en la misma FPGA Intel
Cyclone V DE1-SoC utilizando Intel Quartus Prime, y se someten a los mismos protocolos
de verificación funcional que será la suite riscv-tests y evaluación de rendimiento que serán
| benchmarks | CoreMark | y programas  | de prueba | representativos. |
| ---------- | -------- | ------------ | --------- | ---------------- |
| 7.1.2.     | Unidad   | experimental |           |                  |
En este estudio, la unidad experimental se define como cada instancia sintetizada del
procesador ejecutando un caso de prueba específico bajo condiciones controladas. Es decir,
no se considera como unidad experimental la FPGA física de forma abstracta ni el diseño
RTL en general, sino la configuración concreta del hardware sintetizado correspondiente a
una de las microarquitecturas cuando ejecuta un test o benchmark determinado.
Cada unidad experimental se evalúa de manera independiente durante la ejecución de
cada caso de prueba. El comportamiento se registra mediante instrumentación embebida en
el propio diseño del procesador y en la lógica auxiliar de medición, que incorpora contadores
de ciclos, registros para el Program Counter, señales asociadas a la resolución de hazards y
| estados | de los registros | inter-etapa | del pipeline. |             |
| ------- | ---------------- | ----------- | ------------- | ----------- |
| 7.1.3.  | Número           | de unidades | y respaldo    | estadístico |
Para cada combinación de tratamiento y programa de prueba se ejecutará un mínimo de
cinco (5) réplicas independientes. En cada réplica se realizará una nueva síntesis e implemen-
tación del diseño en Quartus Prime, seguida de la ejecución del mismo conjunto de pruebas
sobre la FPGA, con el fin de capturar posibles variaciones en la frecuencia máxima derivadas
| del flujo | de síntesis | y place-and-route. |     |     |
| --------- | ----------- | ------------------ | --- | --- |
16

Este tamaño muestral busca un equilibrio entre rigor experimental y viabilidad prácti-
ca: cinco ejecuciones permiten estimar estadísticamente la media y una desviación estándar
representativa de F y de las métricas de rendimiento asociadas, sin que el costo compu-
max
tacional de repetir síntesis e implementaciones se vuelva prohibitivo. La elección de cinco
réplicas es consistente con prácticas comunes en evaluación de implementaciones hardware y
benchmarking de sistemas embebidos, donde la variabilidad proviene principalmente de las
heurísticas de las herramientas de síntesis y no de ruido estocástico en la ejecución, y donde
se suelen realizar varias corridas para reportar valores promedio y dispersión básica de las
métricas.
7.1.4. Diseño experimental y asignación
Seadoptaundiseñoexperimentalcontroladodemedidasrepetidas,enelcualcadaprogra-
ma de prueba se ejecuta sobre ambas microarquitecturas bajo condiciones lo más homogéneas
posible: misma frecuencia de reloj configurada en tiempo de síntesis, mismos archivos de en-
trada, mismas opciones de compilación y captura de salidas mediante scripts automatizados
que registran las métricas de interés.
En este contexto no se recurre a una asignación aleatoria de tratamientos en el sentido
clásico, dado que:
Lostratamientoscorrespondenaconfiguracionesdeterministasdehardwaresintetizado.
Todas las ejecuciones se realizan sobre la misma plataforma FPGA bajo condiciones
controladas.
El orden en que se ejecutan los distintos testbenches sobre cada arquitectura no in-
troduce efectos de arrastre, pues cada ejecución comienza desde un estado inicial bien
definido y las corridas son independientes entre sí.
7.1.5. Procedimiento y registro de información
El estudio experimental compara dos microarquitecturas: un procesador RISC-V RV32IM
monociclo y un modelo pipeline de cinco etapas. Para cada tratamiento, el procedimiento
inicia con el flujo de síntesis completo en Intel Quartus Prime a partir del cual se extraen la
frecuencia máxima estimada, el reporte de utilización de recursos y se genera el archivo de
configuración.
Posteriormente,ambasarquitecturasseevalúanmedianteunabateríadepruebasautoma-
tizadas controladas por el entorno de verificación cocotb. Este entorno se encarga de cargar y
ejecutar programas representativos sobre el diseño RTL de cada arquitectura, monitorizando
17

y registrando en tiempo de simulación señales internas clave como el número total de ciclos
de reloj, la cantidad de instrucciones retiradas, el CPI, el IPC y los eventos de hazards en el
| caso | del | pipeline. |     |     |     |     |     |     |     |     |     |
| ---- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Para garantizar la fiabilidad del estudio, cocotb compara automáticamente los estados
finales contra un modelo de referencia en Python, verificando que la ejecución haya sido
funcionalmente correcta antes de proceder al análisis de rendimiento. Cada programa se
ejecutaencincoréplicasportratamientoparaminimizarvariacionesyasegurarlaconsistencia
experimental.
| 7.1.6. |     | Variables |     | de respuesta |     | e   | independientes |     |     |     |     |
| ------ | --- | --------- | --- | ------------ | --- | --- | -------------- | --- | --- | --- | --- |
En esta investigación se registran diversas métricas cuantitativas para evaluar cómo cam-
bia el rendimiento del procesador al emplear una arquitectura monociclo frente a una arqui-
tecturapipelinedecincoetapas.Estasmétricasseagrupanenvariablesderespuesta,variables
| independientes |     |     | y variables |     | de control. |     |     |     |     |     |     |
| -------------- | --- | --- | ----------- | --- | ----------- | --- | --- | --- | --- | --- | --- |
Las variables de respuesta son las que permiten medir el desempeño efectivo del pro-
| cesador |     | en cada | tratamiento. |     | Incluyen:     |     |             |        |              |     |     |
| ------- | --- | ------- | ------------ | --- | ------------- | --- | ----------- | ------ | ------------ | --- | --- |
|         | El  | número  | medio        | de  | ciclos        | por | instrucción | (CPI). |              |     |     |
|         | El  | número  | medio        | de  | instrucciones |     | retiradas   | por    | ciclo (IPC). |     |     |
La capacidad de procesamiento por segundo (throughput), derivada de la combinación
|     | de  | F   | y CPI. |     |     |     |     |     |     |     |     |
| --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
max
La frecuencia máxima alcanzable sin violaciones de temporización (F ) reportada por
max
|     | el  | Timing      | Analyzer. |             |     |       |       |     |     |     |     |
| --- | --- | ----------- | --------- | ----------- | --- | ----- | ----- | --- | --- | --- | --- |
|     | La  | utilización |           | de recursos |     | de la | FPGA. |     |     |     |     |
La latencia total requerida para ejecutar cada programa de prueba.
Estas mediciones se obtienen a partir de contadores internos integrados en el procesa-
dor, de los reportes de síntesis y temporización generados por Intel Quartus Prime y de la
instrumentación de verificación y registro implementada con cocotb.
La variable independiente principal es el tipo de microarquitectura implementada.
Adicionalmente, los distintos programas de prueba utilizados se consideran como un segundo
factor experimental, ya que permiten observar el comportamiento de cada arquitectura bajo
| diferentes |     | patrones  |     | de carga.  |     |              |     |            |                  |            |      |
| ---------- | --- | --------- | --- | ---------- | --- | ------------ | --- | ---------- | ---------------- | ---------- | ---- |
|            | Las |           |     |            |     | son aquellos |     | parámetros | que se mantienen | constantes | para |
|            |     | variables |     | de control |     |              |     |            |                  |            |      |
garantizar una comparación justa entre tratamientos. Entre ellas se incluyen: el conjunto de
18

instrucciones,laplataformahardware,laversióndelasherramientasdesíntesisycompilación
utilizadas, la configuración del entorno de compilación, el conjunto de instrucciones cargado
en memoria para cada prueba y la frecuencia de reloj de entrada configurada para la síntesis
y la ejecución.
7.1.7. Criterios para suspensión o replanteamiento del proyecto
Se establecen criterios explícitos para identificar situaciones en las que la continuación del
proyecto, en los términos originalmente definidos, dejaría de ser viable o metodológicamente
válida. En tales casos, se considerará la suspensión o el replanteamiento del alcance:
Imposibilidad de síntesis en la FPGA objetivo: si alguno de los tratamientos no
puede ser implementado exitosamente en la tarjeta DE1-SoC debido a que la utilización
de recursos supera la capacidad disponible de LUTs, FFs, BRAM o bloques DSP del
dispositivo, aun después de aplicar optimizaciones razonables de diseño, no será posible
realizar la comparación propuesta y se requerirá redefinir el alcance del proyecto.
Corrección funcional no alcanzada: si, tras un número significativo de iteraciones
de depuración, los testbenches basados en cocotb no logran confirmar la corrección
funcional del procesador el proyecto no podrá avanzar a la fase de evaluación de rendi-
miento, dado que cualquier comparación carecería de validez.
Inestabilidad en las métricas entre réplicas: si, después de repetir las mediciones,
no se consigue reproducir resultados consistentes entre réplicas para un mismo trata-
miento y benchmark, por ejemplo, si el coeficiente de variación del CPI entre las cinco
réplicas excede un umbral considerado razonable indicando inestabilidad no explicada
o posibles errores no deterministas en el diseño o en el proceso de medición, será nece-
sario revisar en profundidad la metodología y, de no resolverse, reconsiderar el alcance
del estudio.
Restricciones de tiempo y avance mínimo: si no se logra completar la imple-
mentación básica de ambas microarquitecturas, la verificación funcional y al menos
una iteración completa de evaluación de rendimiento con un conjunto representativo
de unidades experimentales dentro de los primeros cinco meses del proyecto, se debe-
rá evaluar una reducción o ajuste del alcance, priorizando la obtención de resultados
parciales válidos antes que mantener un objetivo irrealizable.
19

7.1.8. Análisis y evaluación de la hipótesis
La evaluación de la hipótesis se basa en el análisis de las variables de respuesta obtenidas
para cada tratamiento: CPI, IPC, throughput y frecuencia máxima. Estas variables permiten
caracterizar el rendimiento de ambas arquitecturas y constituyen la base para determinar si
la microarquitectura pipeline ofrece mejoras cuantificables frente al diseño monociclo.
El análisis comienza con una etapa descriptiva, en la que se resumen las mediciones de
cada tratamiento mediante medidas de tendencia central y dispersión para cada benchmark
y arquitectura. Esta etapa permite identificar patrones generales, variabilidad entre réplicas
y posibles valores atípicos que pudieran influir en la interpretación de los resultados.
Dado el tamaño muestral reducido por combinación de tratamiento y caso de prueba, el
énfasis se pone en la comparación de medias y en el cálculo de métricas derivadas, más que en
la aplicación extensiva de pruebas de significancia. No obstante, cuando resulte pertinente,
se podrán emplear pruebas estadísticas sencillas como apoyo a la interpretación, siempre
dejando claro el tamaño de la muestra y las limitaciones asociadas.
Además de la comparación directa de medias, se calcula el speedup del pipeline respecto
al monociclo en términos de throughput, así como indicadores de eficiencia relativa que
relacionan el rendimiento obtenido con los recursos de FPGA utilizados y el overhead de
recursos del pipeline frente al diseño monociclo. Estas métricas permiten evaluar el trade-off
entre rendimiento y costo en hardware y aportan una base más completa para valorar si la
mejora observada en throughput y F justifica la complejidad adicional de la arquitectura
max
pipeline.
7.1.9. Evaluación de la hipótesis de trabajo
Hipótesis de investigación (H ). La implementación de una microarquitectura RISC-
1
V RV32IM segmentada en cinco etapas sobre FPGA ofrece un rendimiento superior, en
términos de throughput, respecto a un procesador monociclo equivalente, bajo condiciones
controladas de síntesis, verificación y ejecución, manteniendo en ambos casos la corrección
funcional.
Hipótesis nula (H ).Noseobservaunamejoraderendimientoenthroughputafavorde
0
la arquitectura segmentada frente a la monociclo; es decir, la diferencia de throughput entre
ambas microarquitecturas es nula o no favorable al pipeline dentro del margen de variación
experimental.
20

| 7.2. | Hipótesis |     |     |     |     |
| ---- | --------- | --- | --- | --- | --- |
La implementación de una microarquitectura RISC-V RV32IM segmentada en cinco eta-
pas sobre FPGA mejora el rendimiento, en términos de throughput y frecuencia, frente a un
procesador monociclo equivalente, manteniendo la corrección funcional.
| 7.3.     | Actividades |             |                  |                        |        |
| -------- | ----------- | ----------- | ---------------- | ---------------------- | ------ |
|          |             | Desarrollar | en SystemVerilog | las microarquitecturas | RV32IM |
| Objetivo | específico  | 1.          |                  |                        |        |
monociclo y pipeline de cinco etapas con resolución de hazards de datos y control.
Actividad 1.1. Diseñar la microarquitectura monociclo RV32IM, definiendo el camino
de datos completo que incluya ALU, banco de registros, memoria de instrucciones y memoria
de datos, así como la unidad de control y las señales internas necesarias, en concordancia con
| la especificación | RV32IM. |     |     |     |     |
| ----------------- | ------- | --- | --- | --- | --- |
Entregable: Diagrama de bloques funcional y documento descriptivo de la microarquitectura
monociclo.
Codificar en SystemVerilog la microarquitectura monociclo de forma
| Actividad | 1.2. |     |     |     |     |
| --------- | ---- | --- | --- | --- | --- |
modular, sintetizar el diseño en Quartus Prime para la FPGA DE1-SoC y confirmar su
| operación | básica mediante | simulación | funcional. |     |     |
| --------- | --------------- | ---------- | ---------- | --- | --- |
Entregable: Código fuente SystemVerilog de la microarquitectura monociclo y reporte de
| síntesis | inicial. |     |     |     |     |
| -------- | -------- | --- | --- | --- | --- |
Actividad 1.3.Diseñarlamicroarquitecturapipelinedecincoetapas(IF,ID,EX,MEM,
WB), definiendo los registros interetapa, la unidad de forwarding, la unidad de detección de
hazards de datos y la lógica de flush para el manejo de hazards de control.
Entregable: Diagrama de bloques funcional y documento descriptivo de la microarquitectura
pipeline.
Actividad 1.4.CodificarenSystemVeriloglamicroarquitecturapipelinedeformamodu-
lar, integrar sus componentes, sintetizar el diseño en Quartus Prime para la FPGA DE1-SoC
| y validar | su operación | básica mediante | simulación. |     |     |
| --------- | ------------ | --------------- | ----------- | --- | --- |
Entregable: CódigofuenteSystemVerilogdelamicroarquitecturapipelineyreportedesíntesis
inicial.
Objetivo específico 2. Verificar la corrección funcional de ambas implementaciones
mediante la suite riscv-tests y testbenches desarrollados con cocotb, cubriendo el conjunto
| de instrucciones | RV32IM | completo. |     |     |     |
| ---------------- | ------ | --------- | --- | --- | --- |
Actividad 2.1. Elaborar un plan de verificación que cubra las instrucciones base RV32I,
las instrucciones de la extensión M, casos representativos de hazards de datos, hazards de
| control | y casos límite | como división | por cero y overflow. |     |     |
| ------- | -------------- | ------------- | -------------------- | --- | --- |
21

Entregable: Documento con la lista clasificada de casos de prueba y la cobertura esperada
| sobre el | conjunto | de  | instrucciones |     | RV32IM. |     |     |     |     |
| -------- | -------- | --- | ------------- | --- | ------- | --- | --- | --- | --- |
Desarrollar y ejecutar testbenches automatizados con cocotb para ambas
| Actividad |     | 2.2. |     |     |     |     |     |     |     |
| --------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
microarquitecturas, comparando los resultados obtenidos con un modelo de referencia en
| Python | y ejecutando |     | la  | suite completa |     | de riscv-tests. |     |     |     |
| ------ | ------------ | --- | --- | -------------- | --- | --------------- | --- | --- | --- |
Entregable: Scripts de cocotb, reporte de resultados pass/fail por instrucción y evidencia de
| conformidad | funcional |     | para | ambas | implementaciones. |     |     |     |     |
| ----------- | --------- | --- | ---- | ----- | ----------------- | --- | --- | --- | --- |
3.Compararexperimentalmenteambasmicroarquitecturasmidien-
| Objetivo |     | específico |     |     |     |     |     |     |     |
| -------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
do frecuencia máxima, CPI efectivo, throughput y utilización de recursos sobre la FPGA
DE1-SoC.
Actividad 3.1. Definir el protocolo de medición experimental, seleccionando programas
de prueba representativos, estableciendo condiciones de síntesis homogéneas (misma versión
de Quartus, mismas restricciones de temporización y mismo dispositivo) y determinando el
| número | de réplicas |     | por tratamiento. |     |     |     |     |     |     |
| ------ | ----------- | --- | ---------------- | --- | --- | --- | --- | --- | --- |
Entregable: Documento del protocolo experimental con los parámetros de síntesis, lista de
| benchmarks | y   | plan | de réplicas. |     |     |     |     |     |     |
| ---------- | --- | ---- | ------------ | --- | --- | --- | --- | --- | --- |
Actividad 3.2. Ejecutar el protocolo de medición para ambas microarquitecturas, rea-
lizando las síntesis e implementaciones en Quartus Prime, extrayendo la frecuencia máxima
mediante el Timing Analyzer y registrando la utilización de LUTs, FFs, memoria y bloques
| DSP en | cada réplica. |     |     |     |     |     |     |     |     |
| ------ | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Entregable: Tablas de resultados de Fmax y utilización de recursos para ambas arquitecturas.
Medir el CPI efectivo, IPC y throughput en hardware para ambas ar-
| Actividad |     | 3.3. |     |     |     |     |     |     |     |
| --------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
quitecturas utilizando contadores embebidos instrumentados mediante cocotb, y calcular el
speedup y la eficiencia relativa del pipeline respecto al diseño monociclo.
Entregable: TablasdeCPI,throughputyspeedup,juntoconunanálisisestadísticodescriptivo
| de las   | réplicas | y un       | reporte | comparativo |     | final.    |                  |                |          |
| -------- | -------- | ---------- | ------- | ----------- | --- | --------- | ---------------- | -------------- | -------- |
|          |          |            |         | Desarrollar |     | un módulo | de visualización | de los estados | internos |
| Objetivo |          | específico |         | 4.          |     |           |                  |                |          |
del pipeline sobre la FPGA DE1-SoC como contribución al uso docente.
Actividad 4.1. Definir las señales internas del pipeline que serán expuestas para vi-
sualización, tales como registros interetapa, PC, señales de hazard y señales de control, y
| seleccionar | el medio |     | de salida | disponible |     | en la DE1-SoC. |     |     |     |
| ----------- | -------- | --- | --------- | ---------- | --- | -------------- | --- | --- | --- |
Entregable: Documento con el esquema de visualización propuesto y la lista de señales selec-
cionadas.
Desarrollar en SystemVerilog el módulo de visualización e integrarlo con
| Actividad     |     | 4.2.      |     |     |     |     |     |     |     |
| ------------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
| el procesador |     | pipeline. |     |     |     |     |     |     |     |
Entregable: Código SystemVerilog del módulo de visualización integrado en el repositorio del
22

proyecto, acompañado de capturas fotográficas y tabla de trazas ciclo a ciclo que documenten
su operación correcta en ejecución sobre la FPGA DE1-SoC para al menos un programa de
prueba.
23

8. Aportes
Evidencia comparativa entre monociclo y pipeline RV32IM en Cyclone V
Conjunto de datos experimentales que cuantifica, bajo un protocolo homogéneo de
síntesis y medición, la diferencia real en frecuencia máxima, CPI efectivo, throughput
y utilización de recursos entre las microarquitecturas monociclo y pipeline de cinco
etapas del mismo núcleo RV32IM sobre la FPGA Cyclone V DE1-SoC. Este aporte
constituye evidencia replicable frente a una brecha identificada en la literatura, donde
no existen comparaciones directas y controladas para este par de arquitecturas en dicha
plataforma.
Repositorio abierto con implementaciones monociclo y pipeline RV32IM
Código fuente completo en SystemVerilog de ambas microarquitecturas, monociclo y
pipeline de cinco etapas con resolución de hazards de datos y control, publicado en
un repositorio público y documentado para su reutilización en contextos de docencia,
extensión de la ISA RISC-V y experimentos de rendimiento posteriores.
Suite de verificación cocotb para RV32IM
Conjunto de testbenches automatizados desarrollados en cocotb que cubren el conjunto
de instrucciones RV32IM completo, incluyendo casos de hazards de datos y control, así
como operaciones de la extensión M, utilizando un modelo de referencia en Python.
Este aporte sirve como punto de partida reutilizable para la verificación funcional de
otros núcleos RISC-V.
Módulo de visualización de estados internos del pipeline
Módulo implementado en SystemVerilog, integrable en la FPGA DE1-SoC, que permite
exponer en tiempo casi real los registros interetapa, señales de control y eventos de
hazarddurantelaejecucióndelprocesador,conpotencialusocomoherramientadocente
en cursos de arquitectura de computadores.
24

| 9. Marco            | referencial |                 |            |
| ------------------- | ----------- | --------------- | ---------- |
| 9.1. Marco          | teórico     |                 |            |
| 9.1.1. Arquitectura |             | de Computadores | y Pipeline |
Según Patterson y Hennessy (2017), el pipelining es una técnica de implementación clave
donde múltiples instrucciones se superponen en ejecución, funcionando de manera análoga a
una línea de ensamblaje industrial. Los autores describen las cinco etapas clásicas del pipeline
RISC:Instruction Fetch (IF),Instruction Decode (ID),Execute (EX),Memory Access (MEM)
yWrite Back (WB),ydesarrollanlasecuacionesfundamentalesderendimientoquerelacionan
el tiempo de ejecución con el número de instrucciones, los ciclos por instrucción (CPI) y el
tiempo de ciclo de reloj. Un procesador monociclo mantiene un CPI = 1 pero requiere un
ciclo de reloj extenso determinado por la instrucción más lenta; en contraste, un procesador
segmentado busca alcanzar un CPI cercano a 1 permitiendo ciclos de reloj significativamente
más cortos.
Sin embargo, el rendimiento del pipeline se ve afectado por tres tipos de hazards o riesgos:
1. Hazards estructurales: Causados por conflictos de recursos en el hardware.
2. Resultantes de dependencias entre instrucciones que requieren
| Hazards    | de datos:        |     |     |
| ---------- | ---------------- | --- | --- |
| resultados | aún no escritos. |     |     |
3. Introducidos por instrucciones de salto que alteran el flujo se-
| Hazards | de control: |     |     |
| ------- | ----------- | --- | --- |
cuencial.
Para mitigar estos efectos se presentan técnicas de resolución como el forwarding, el stalling
y la predicción de saltos, que constituyen la base teórica para comprender la mejora del
throughput en la microarquitectura RV32IM segmentada.(Patterson & Hennessy, 2017)
| 9.1.2. Diseño | Digital | y Arquitectura | RISC-V |
| ------------- | ------- | -------------- | ------ |
Para la implementación práctica en hardware, Harris y Harris (2021) proporcionan una
transición integral desde los fundamentos del diseño digital hasta la construcción de arqui-
tecturas complejas, utilizando el conjunto de instrucciones RISC-V como caso de estudio
unificador. El texto detalla la especificación RV32I y sus extensiones estándar, con especial
énfasis en la extensión M para operaciones de multiplicación y división por hardware, y des-
cribe los formatos de instrucción (R, I, S, B, U, J), incluyendo diagramas precisos sobre la
codificación de campos como opcode, funct3, funct7, registros fuente/destino e inmediatos.
Los autores presentan dos implementaciones de referencia cruciales para este proyecto:
25

|            |                |        | Una implementación |          | donde cada | instrucción        | se ejecuta | en  |
| ---------- | -------------- | ------ | ------------------ | -------- | ---------- | ------------------ | ---------- | --- |
| Procesador | monociclo:     |        |                    |          |            |                    |            |     |
| un         | único ciclo de | reloj. |                    |          |            |                    |            |     |
|            |                |        | Un diseño          | de cinco | etapas que | requiere registros | interetapa |     |
| Procesador | segmentado:    |        |                    |          |            |                    |            |     |
para almacenar señales de control y datos entre fases consecutivas.
Para asegurar la corrección funcional del diseño segmentado, los autores detallan la lógica de
detección de hazards y la unidad de forwarding, y proponen un enfoque de diseño modular
en SystemVerilog que facilita la verificación y el debugging de cada módulo independiente
| sobre  | la FPGA DE1-SoC.(Harris |         | & Harris, | 2021) |     |     |     |     |
| ------ | ----------------------- | ------- | --------- | ----- | --- | --- | --- | --- |
| 9.1.3. | Especificación          | oficial | RISC-V    |       |     |     |     |     |
Waterman y Asanović (2019) presentan la especificación oficial del conjunto de instruc-
ciones RISC-V a nivel de usuario, definiendo formalmente el conjunto base RV32I y las
extensiones estándar. La obra describe para cada instrucción su semántica precisa, la co-
dificación binaria y el comportamiento observable, estableciendo la referencia de corrección
| funcional | para cualquier | implementación |     | compatible. |     |     |     |     |
| --------- | -------------- | -------------- | --- | ----------- | --- | --- | --- | --- |
En la especificación se introduce un conjunto base mínimo (RV32I), con 47 instrucciones
suficientes para servir como objetivo de compilador, que puede ampliarse mediante extensio-
nes opcionales identificadas por letras. La extensión estándar M incorpora ocho instrucciones
aritméticas (MUL, MULH, MULHU, MULHSU, DIV, DIVU, y REMU), permitiendo que una im-
REM
plementación RV32I se extienda a RV32IM manteniendo la compatibilidad con la semántica
| definida | por la ISA. |     |     |     |     |     |     |     |
| -------- | ----------- | --- | --- | --- | --- | --- | --- | --- |
Esta especificación es fundamental para el proyecto porque fija el comportamiento obser-
vabledelprocesadorysirvecomocontratoformaltantoparaeldiseñodelamicroarquitectura
como para la construcción de testbenches que comparan resultados contra un modelo ISA.
9.1.4. Métricas de rendimiento en arquitectura de computadores
Patterson y Hennessy (2017) formulan la ecuación clásica de rendimiento donde el tiem-
po de CPU se expresa como el producto entre el número de instrucciones ejecutadas, el
CPI medio y el tiempo de ciclo de reloj, descomponiendo el rendimiento en tres factores
independientes que permiten analizar por separado el impacto de optimizaciones a nivel de
| compilador, | de microarquitectura |     | y de hardware. |     |     |     |     |     |
| ----------- | -------------------- | --- | -------------- | --- | --- | --- | --- | --- |
Yi et al. (2020) reevalúan el uso de CPI como métrica de rendimiento y muestran que
puede presentar sesgos asociados a la frecuencia de núcleo y a la intensidad de carga, de modo
que un CPI aparentemente menor no siempre se traduce en un menor tiempo de ejecución
observado. Aunque su análisis se desarrolla en entornos de computación en nube con escalado
26

dinámicodefrecuencia,laobservacióndefondoesrelevanteparaesteproyecto:elCPIefectivo
debe reportarse siempre junto con la frecuencia de operación y el throughput resultante, no
de forma aislada.
9.1.5. Síntesis en FPGA y análisis de timing
Chu (2011) presenta una metodología práctica de diseño para FPGAs utilizando System-
Verilog, mostrando cómo las descripciones RTL se traducen en LUTs, flip-flops, memorias
embebidas y bloques DSP. El texto enfatiza el uso de estructuras modulares para obtener
implementaciones eficientes y portables, y destaca que la inserción de registros intermedios
para segmentar caminos combinacionales largos es la técnica clave para aumentar la frecuen-
cia máxima de operación, al reducir la profundidad lógica entre registros consecutivos. Este
enfoque introduce un compromiso entre rendimiento, área y latencia que debe considerarse
explícitamente en el diseño del procesador sobre FPGA.
9.2. Estado del arte
9.2.1. Introducción
La arquitectura RISC-V ha experimentado un crecimiento sostenido en la última década,
consolidándose como una alternativa abierta y flexible para la investigación y el desarrollo de
procesadores, gracias a su especificación libre y extensible.(Patterson & Hennessy, 2017; Wa-
terman & Asanović, 2019) Esta apertura ha favorecido la proliferación de núcleos RISC-V
de propósito general y embebido, muchos de ellos orientados específicamente a su imple-
mentación como softcores sobre FPGA en contextos académicos e industriales.(Heinz et al.,
2019)
La posibilidad de sintetizar microarquitecturas RISC-V en FPGAs ha democratizado el
acceso a plataformas de prototipado rápido, permitiendo a universidades y grupos de inves-
tigación desarrollar y evaluar sus propios diseños sin la barrera de licencias propietarias.(Wei
et al., 2024) Sin embargo, los estudios existentes suelen centrarse en una única microarqui-
tectura o bien en comparaciones entre diferentes núcleos RISC-V ya existentes, más que en
comparaciones controladas entre variantes del mismo procesador sobre una misma FPGA.
En particular, la literatura científica revisada no ofrece todavía un análisis que compare,
bajo condiciones de síntesis y medición homogéneas, una implementación monociclo y una
implementaciónsegmentadadeunmismonúcleoRV32IMenunaplataformaFPGAconcreta,
reportando sistemáticamente métricas como frecuencia máxima, CPI/IPC y throughput. Este
vacío justifica la necesidad de un estudio experimental que contraste directamente ambas
27

microarquitecturas dentro de un marco de evaluación común.(Heinz et al., 2019; Lazzeri et
al., 2024)
A partir de esta observación, el presente estado del arte organiza y analiza críticamente
| los trabajos        | previos | en            | seis         | ejes                | temáticos:      |              |          |     |
| ------------------- | ------- | ------------- | ------------ | ------------------- | --------------- | ------------ | -------- | --- |
| 1. Implementaciones |         |               | monociclo    |                     | de RV32I/RV32IM |              | en FPGA. |     |
| 2. Implementaciones |         |               | segmentadas  |                     | de              | RV32I/RV32IM | en FPGA. |     |
| 3. Técnicas         |         | de resolución |              | de                  | hazards.        |              |          |     |
| 4. Estudios         |         | comparativos  |              | multi-arquitectura. |                 |              |          |     |
| 5. Metodologías     |         | de            | verificación |                     | funcional.      |              |          |     |
| 6. Benchmarks       |         | y             | métricas     | de                  | rendimiento.    |              |          |     |
Este análisis permite identificar la brecha de conocimiento que el proyecto pretende abor-
dar, situando la comparación entre procesador monociclo y pipeline RV32IM sobre FPGA
| dentro | del contexto     | actual |     | de investigación |     | en RISC-V.      |     |         |
| ------ | ---------------- | ------ | --- | ---------------- | --- | --------------- | --- | ------- |
| 9.2.2. | Implementaciones |        |     | monociclo        |     | de RV32I/RV32IM |     | en FPGA |
Las arquitecturas monociclo representan el enfoque más directo para implementar un
procesador RISC-V, en el que cada instrucción se completa conceptualmente en un único
ciclo de reloj, reutilizando un mismo datapath para todas las operaciones.(Harris & Harris,
2021) Esta simplicidad estructural y de control hace que los procesadores de ciclo único sean
especialmente atractivos con fines docentes, al facilitar la comprensión del flujo de datos y
de las señales de control en la ruta de datos completa.(Anjana et al., 2025; Harris & Harris,
2021)
Sin embargo, el requisito de que todas las instrucciones respeten el mismo periodo de
reloj implica que el tiempo de ciclo debe dimensionarse según el camino crítico más largo, lo
que limita la frecuencia máxima alcanzable y, por tanto, el rendimiento global del procesador
en tecnologías FPGA modernas.(Chu, 2011; Patterson & Hennessy, 2017) Aunque las im-
plementaciones monociclo de núcleos RV32I/RV32IM sobre FPGA son valiosas como primer
paso y como plataforma educativa, suelen considerarse un punto de partida para diseños más
avanzados basados en microarquitecturas segmentadas o multiciclo.
28

9.2.3. Procesador RV32I monociclo sobre FPGA Intel
Goh y Uttraphan (2024) presentan el diseño e implementación FPGA de un procesador
RV32I de ciclo único denominado UTHM-RISC-V, codificado en Verilog HDL y sintetizado
con Intel Quartus Prime, que soporta 23 instrucciones del conjunto base RV32I. Tras síntesis
e implementación sobre dispositivo Intel FPGA, el diseño alcanza una frecuencia máxima de
30,35MHz, con un CPI igual a 1,0 coherente con la naturaleza monociclo de la arquitectura,
y ocupa 5,796 elementos lógicos (LUTs), con un consumo de potencia total estimado en
424,45mW reportado por el Power Analyzer de Quartus. La verificación funcional se realiza
mediante simulación en ModelSim, confirmando la ejecución correcta de las 23 instrucciones
implementadas.
Este estudio ofrece un punto de referencia cuantitativo para arquitecturas monociclo
RV32I sobre plataformas Intel FPGA, con métricas concretas de frecuencia máxima, utiliza-
ción lógica y consumo que permiten valorar si una implementación segmentada en la misma
familia FPGA justifica su mayor complejidad mediante mejoras proporcionales de through-
put. No obstante, el trabajo se limita a un subconjunto de 23 instrucciones del conjunto base
RV32I, sin incluir la extensión M de multiplicación y división, y no reporta resultados sobre
benchmarks estandarizados como CoreMark o Dhrystone, lo que deja abierta la cuestión del
rendimiento bajo cargas de trabajo más representativas.
9.2.4. Procesador RV32I monociclo con verificación por suite oficial
Anjana et al. (2025) presentan una implementación RV32I de ciclo único sobre FPGA
Xilinx (familia Spartan), describiendo el procesador en Verilog HDL con componentes modu-
larmente separados: memoria de instrucciones, banco de registros, ALU, memoria de datos
y unidad de control. El diseño, sintetizado con Xilinx Vivado e ISE, alcanza una frecuencia
máxima de 32MHz con un consumo de potencia estimado en 7,9mW sobre Spartan-3E, po-
sicionando esta implementación como una opción de bajo consumo para sistemas embebidos
con restricciones energéticas.
La verificación funcional se realiza mediante simulación en Vivado, confirmando la opera-
ción correcta de las instrucciones del conjunto base RV32I bajo los casos de prueba definidos
por los autores. Este trabajo aporta una referencia de eficiencia energética para procesadores
monociclo RV32I en FPGAs de bajo coste, complementando los datos de utilización lógica y
frecuencia reportados por Goh y Uttraphan (2024) para la familia Intel. Al igual que otros
trabajos centrados en RV32I, este estudio no incorpora la extensión M ni evalúa arquitec-
turas segmentadas, por lo que no aborda directamente el impacto del pipelining sobre el
throughput ni el espacio de diseño rendimiento-área.
29

9.2.5. Síntesis comparativa de implementaciones monociclo
Los estudios revisados muestran que arquitecturas monociclo RV32I implementadas sobre
FPGAs de capacidad media alcanzan frecuencias máximas en el rango de 30–45MHz, limita-
das por el camino crítico combinacional que traversa secuencialmente las etapas funcionales
necesarias para completar cada instrucción en un único ciclo de reloj. (Anjana et al., 2025) El
CPI medio es igual a 1,0 por definición de la microarquitectura de ciclo único, mientras que la
utilización de recursos lógicos varía según la familia FPGA, el subconjunto de instrucciones
implementado y las opciones de síntesis, resultando difícil establecer un rango universalmente
representativo sin condiciones de síntesis homogéneas.
Entre las ventajas de estas implementaciones destacan la simplicidad conceptual, la faci-
lidad de depuración y la ausencia de hazards entre instrucciones, al no existir solapamiento
temporal en la ejecución.(Harris & Harris, 2021) En contrapartida, la frecuencia de reloj está
inherentemente limitada por el camino crítico más largo y el throughput resultante es subóp-
timo frente a arquitecturas segmentadas, especialmente en FPGAs modernas diseñadas para
explotar el pipelining profundo.(Patterson & Hennessy, 2017)
Una limitación presente en los trabajos revisados es que ninguno implementa la exten-
sión M de RISC-V, la cual introduce operaciones de mayor latencia que condicionan tanto
el diseño del datapath como las estrategias de segmentación.(Waterman & Asanović, 2019)
Esta ausencia impide evaluar el impacto de instrucciones aritméticas complejas en el equili-
brio rendimiento-recursos de las arquitecturas monociclo frente a sus contrapartes pipeline,
dejando abierta la cuestión que el presente proyecto aborda al considerar explícitamente una
microarquitectura RV32IM segmentada.
9.2.6. Implementaciones pipeline de RV32I/RV32IM en FPGA
Las arquitecturas pipeline de cinco etapas constituyen el paradigma dominante en proce-
sadores RISC modernos, dividiendo la ejecución de instrucciones en fases especializadas de
búsqueda (IF), decodificación (ID), ejecución (EX), acceso a memoria (MEM) y escritura de
resultados (WB) para permitir el solapamiento temporal de múltiples instrucciones.(Harris &
Harris, 2021; Patterson & Hennessy, 2017) Este enfoque reduce el período de reloj asociado al
camino crítico de cada etapa individual y aumenta el throughput al acercar el CPI efectivo a
1 en condiciones ideales, a costa de introducir hazards que deben tratarse mediante unidades
de control adicionales, técnicas de forwarding y mecanismos de parada.
Diversos trabajos recientes han implementado núcleos RV32I con pipeline de cinco etapas
sobre FPGA, explotando precisamente esta división en etapas para alcanzar frecuencias de
operación superiores a las de sus equivalentes monociclo e integrar técnicas de optimización
30

como predicción de saltos o mejoras en la unidad de decodificación.(Najjar et al., 2018;
Wei et al., 2024) En estos diseños, la segmentación del datapath y la incorporación de lógica
específicapararesolucióndehazardsdedatosydecontrolsonelementoscentralesparalograr
un buen compromiso entre rendimiento, uso de recursos lógicos y complejidad de verificación
en plataformas FPGA.
9.2.7. Pipeline RV32I optimizado con técnicas avanzadas de resolución de ha-
zards
Wei et al. (2024) presentan un procesador RV32I de cinco etapas implementado en FPGA
Xilinx Artix-7, cuyo diseño se centra en optimizar el rendimiento mediante mejoras en la
unidad de decodificación y en el tratamiento de saltos de control. El núcleo, descrito en
Verilog HDL, incorpora mecanismos de resolución de dependencias y optimizaciones en la
ruta de control para reducir la degradación de CPI debida a hazards de datos y de control,
dentro de la estructura clásica de pipeline IF-ID-EX-MEM-WB.
Los resultados experimentales muestran que, tras aplicar las técnicas propuestas, el proce-
sador alcanza un rendimiento de 3,11 CoreMark/MHz, lo que supone una mejora aproxima-
da del 11,07 % frente a una versión base sin optimizaciones, manteniendo una frecuencia de
operación adecuada para la familia Artix-7. El uso de CoreMark como métrica normalizada
permite comparar la eficiencia arquitectural del diseño independientemente de la frecuencia
absoluta, destacando el impacto de las optimizaciones de decodificación y predicción de saltos
sobre el throughput efectivo.
El estudio cuantifica además el coste en recursos de las mejoras introducidas, mostrando
unaumentomoderadodelusodeLUTsasociadoalalógicaadicionaldecontrolyresoluciónde
hazards, a cambio de un incremento significativo de rendimiento medido por instrucción. Este
compromiso área-rendimiento proporciona un punto de referencia relevante para el presente
proyecto, al ilustrar cómo técnicas de resolución de dependencias y optimización del flujo
de instrucciones pueden traducirse en mejoras medibles de CoreMark/MHz en procesadores
RISC-V pipeline sobre FPGA.
9.2.8. Catálogo y evaluación in-hardware de cores RISC-V open-source
Heinz et al. (2019) realizan una evaluación in-hardware de un conjunto de softcores RISC-
V de código abierto sobre FPGAs Xilinx Artix-7 y Kintex-7, abarcando tanto núcleos mini-
malistascomodiseñosdemayorrendimiento.Sumetodologíaincluyesíntesis,place-and-route
y ejecución directa del benchmark CoreMark en FPGA, repitiendo el flujo de implementación
física cinco veces por núcleo para cuantificar la variabilidad de F debida a las herramientas
max
31

de síntesis.
Los resultados ponen de manifiesto un espectro amplio de compromisos entre recursos
y rendimiento: núcleos muy compactos como PicoRV32 priorizan el ahorro de LUTs y FFs
a costa de un menor rendimiento en CoreMark/MHz, mientras que diseños más complejos
alcanzan valores significativamente superiores pero con un coste de área difícilmente asu-
mible en FPGAs educativas de gama media. Entre ambos extremos, núcleos de clase mi-
crocontrolador como Ibex ofrecen configuraciones balanceadas, con rendimientos en torno a
2–3 CoreMark/MHz y un uso moderado de recursos lógicos, lo que los hace atractivos para
aplicaciones embebidas y docencia.
El estudio cuantifica asimismo la variabilidad de síntesis, observando desviaciones típicas
del orden del 3 % en F entre distintas corridas del flujo EDA, lo que subraya la necesidad
max
de reportar promedios o rangos en lugar de valores puntuales aislados. Considerando que la
FPGA Intel Cyclone V de la placa DE1-SoC dispone de un orden de magnitud similar de
recursos lógicos que las Artix-7 utilizadas en el estudio, los resultados sugieren que diseños
balanceados del tipo Ibex son objetivos alcanzables para un núcleo RV32IM segmentado en
este proyecto, con un presupuesto razonable de 5000–10000 LUTs para el procesador. (Heinz
et al., 2019; Wei et al., 2024)
9.2.9. Síntesis comparativa de implementaciones pipeline
LostrabajosanalizadossobrenúcleosRV32IdecincoetapassegmentadasenFPGAmues-
tran que la segmentación permite alcanzar frecuencias de operación superiores a las de imple-
mentaciones monociclo en la misma familia de dispositivos, gracias a la reducción del camino
crítico por etapa.(Harris & Harris, 2021; Patterson & Hennessy, 2017) La eficiencia arqui-
tectural medida mediante CoreMark/MHz —métrica que normaliza el rendimiento respecto
a la frecuencia de operación— se sitúa en el entorno de 2–3 CoreMark/MHz para núcleos
balanceados de clase microcontrolador, según el catálogo de Heinz et al. (2019), y alcanza
3,11 CoreMark/MHz en el procesador NRP optimizado de Wei et al. (2024), con una mejora
del 11,07 % respecto a la versión base del mismo diseño.
En términos de recursos lógicos, las arquitecturas segmentadas incorporan registros in-
teretapa, lógica de forwarding y unidades de detección de hazards que incrementan el uso
de LUTs respecto a implementaciones monociclo equivalentes, aunque la magnitud exacta
de ese incremento depende de las opciones de síntesis y de la familia FPGA, y varía entre
los trabajos revisados sin que sea posible establecer un rango representativo a partir de las
fuentes disponibles.
En conjunto, los resultados disponibles apuntan a un compromiso favorable entre recur-
sos y rendimiento para las microarquitecturas segmentadas, pero la mayoría de los estudios
32

evalúan únicamente la variante pipeline o comparan varios cores distintos, sin disponer de
un procesador monociclo y uno segmentado del mismo diseño evaluados en la misma FPGA
bajo un protocolo de medición homogéneo, lo que dificulta valorar de forma controlada si el
overhead en recursos y complejidad se justifica plenamente.
9.2.10. Técnicas de resolución de hazards en arquitecturas pipeline
. Los hazards representan situaciones que impiden el flujo ideal de instrucciones en un
pipeline, incrementando el CPI efectivo y degradando el rendimiento global del procesador al
introducir ciclos de espera adicionales. En la literatura clásica de arquitectura de computado-
res se distinguen tres categorías principales: hazards de datos, originados por dependencias
entre instrucciones; hazards de control, asociados a cambios en el flujo de ejecución debidos
a saltos y bifurcaciones; y hazards estructurales, causados por conflictos en el uso simultáneo
de recursos hardware compartidos.(Patterson & Hennessy, 2017)
Análisis sistemático de técnicas de resolución de hazards Najjar et al. (2018) estu-
dian de forma sistemática distintas técnicas de resolución de hazards en un procesador RISC
de 32 bits con pipeline de cinco etapas, identificando y clasificando los hazards que aparecen
en la arquitectura propuesta, diseñando soluciones específicas para cada tipo e integrando la
lógica de gestión de hazards en la unidad de control del procesador.
Entre las técnicas implementadas se encuentran esquemas de forwarding mediante multi-
plexores adicionales en las entradas de la ALU para resolver dependencias de datos recientes,
mecanismos de stalling que insertan burbujas cuando el reenvío no es suficiente, y una lógica
de predicción y gestión de saltos que reduce la penalización asociada a los hazards de con-
trol. Estas técnicas se modelan y validan mediante simulaciones a nivel RTL, comparando el
comportamientodelpipelineantesydespuésdeactivarlasunidadesderesolucióndehazards.
Los autores muestran que la combinación de forwarding y stalling adecuadamente con-
trolados reduce de forma significativa el número de ciclos de espera debidos a dependencias
de datos, mientras que la mejora en el tratamiento de saltos disminuye el coste medio de
las instrucciones de control sobre el CPI efectivo. El análisis de síntesis indica que la lógica
adicional de detección de hazards, multiplexores de reenvío y control de saltos introduce un
incremento moderado en el uso de recursos lógicos, pero aporta una mejora clara en el ren-
dimiento medida en términos de ciclos por instrucción, lo que respalda la idea de que estas
técnicas son costo-efectivas en arquitecturas pipeline.
33

9.2.11. Estudios comparativos multi-arquitectura
Los estudios que comparan procesadores RISC-V con arquitecturas alternativas como
ARM o MIPS, así como los que evalúan múltiples implementaciones de núcleos RISC-V,
proporcionan un contexto útil para situar el rendimiento esperado de diseños RV32IM dentro
del espectro de procesadores RISC embebidos.(Heinz et al., 2019; Liu et al., 2021)
Comparación cuantitativa RISC-V vs. ARM vs. MIPS Liu et al. (2021) presentan
una comparación experimental de sistemas basados en RISC-V, ARM Cortex y MIPS bajo
condiciones controladas, empleando herramientas de benchmark de propósito general (Unix-
Bench y LMbench) para evaluar métricas como eficiencia de cómputo, ancho de banda de
comunicación local y latencias de acceso, normalizando los resultados para eliminar sesgos
tecnológicos entre plataformas.
Los resultados muestran que RISC-V se sitúa en una posición intermedia: presenta alta
capacidad de cómputo científico y gran ancho de banda de comunicación local, pero exhibe
mayores latencias de acceso a ficheros y comunicación que MIPS y ARM en las condiciones
evaluadas. Este tipo de estudios sugiere que, para ser competitivos, diseños RV32I/RV32IM
de cinco etapas deben aspirar a CPI cercanos a 1 en cargas de trabajo típicas y a valores
de rendimiento normalizado comparables a los de otros procesadores RISC embebidos de
propósito general.
Impacto de la extensión M en el rendimiento Islam et al. (2020) analizan específi-
camente el impacto de la extensión M de RISC-V sobre el rendimiento de un procesador de
cinco etapas implementado como softcore en FPGA Artix-7. Partiendo de la arquitectura
base RVCoreP (RV32I), proponen la variante RVCoreP-32IM con soporte hardware para la
extensión M y evalúan distintas implementaciones de multiplicadores: versiones iterativas
basadas en radix-4 y variantes que explotan bloques DSP dedicados de la FPGA.
Usando benchmarks Dhrystone, CoreMark y Embench, muestran que RV32IM proporcio-
na mejoras de rendimiento de 1,87x con multiplicador radix-4 y de 3,13x con multiplicador
basado en bloques DSP, respecto a la versión base RV32I. Al mismo tiempo, el estudio
cuantifica el incremento de recursos lógicos y de bloques DSP asociado a la extensión M, evi-
denciando un overhead apreciable de área que debe sopesarse frente a los speedups logrados
en aplicaciones intensivas en operaciones aritméticas.(Islam et al., 2020)
En el contexto de este proyecto, estos trabajos sugieren que un diseño RV32IM pipeli-
ne bien afinado debería buscar un CPI efectivo próximo a 1 en benchmarks mixtos y un
rendimiento normalizado en el rango típico de núcleos RISC-V embebidos, asumiendo un
incremento razonable en LUTs y uso de DSPs frente a RV32I monociclo.(Islam et al., 2020;
34

Liu et al., 2021)
9.2.12. Metodologías de verificación funcional
La verificación funcional rigurosa es crítica para garantizar que las implementaciones de
procesadores ejecutan correctamente todas las instrucciones de la ISA según la especificación,
especialmente al comparar arquitecturas como monociclo y pipeline, donde errores sutiles
relacionados con hazards pueden pasar desapercibidos en pruebas superficiales.
Suite riscv-tests como referencia de conformidad Lasuiteoficialriscv-tests,manteni-
da en el repositorio riscv-software-src/riscv-tests, se ha consolidado como referencia
de facto para verificar conformidad ISA a nivel de instrucciones en procesadores RISC-V.
Incluye grupos de pruebas dirigidos para conjuntos como RV32I y RV32IM, con tests unita-
rios que ejercitan instrucciones individuales y combinaciones básicas de operaciones.(RISC-V
Foundation, 2019)
En el contexto de este proyecto, exigir que tanto la versión monociclo como la segmentada
RV32IM superen el conjunto completo de pruebas de riscv-tests correspondiente se considera
un requisito mínimo para que cualquier comparación de rendimiento entre ambas arquitec-
turas sea válida.(lowRISC, 2019)
Cocotb como framework de verificación Cocotb es un framework de verificación ba-
sado en Python que permite escribir testbenches que interactúan con simuladores HDL como
Icarus Verilog, Verilator o ModelSim mediante cosimulación, ofreciendo una alternativa fle-
xible a entornos basados en SystemVerilog y UVM.(cocotb contributors, 2019)
Un estudio comparativo reciente sobre verificación de un módulo AES-128 analiza Cocotb
frente a UVM en términos de productividad, cobertura y tiempo de simulación. Los autores
muestran que Cocotb logra una cobertura funcional comparable o superior a UVM, con un
esfuerzo de construcción del testbench menor, a costa de tiempos de simulación mayores
debidos al overhead de la cosimulación Python-HDL. El entorno Python reduce la barrera de
entrada y facilita la extensión de casos de prueba, lo que lo convierte en una opción adecuada
para verificación funcional en proyectos académicos de diseño de procesadores.(Susithra et
al., 2024)
9.2.13. CoreMark como benchmark estándar para procesadores embebidos
CoreMark, desarrollado por el consorcio EEMBC, se ha consolidado como un benchmark
estándar para evaluar el rendimiento de procesadores embebidos, sustituyendo progresiva-
mente a Dhrystone gracias a un diseño que reduce la dependencia de la librería estándar y
35

dificulta las optimizaciones no representativas del compilador.(Arm Limited, 2022; EEMBC,
n.d.) El núcleo del benchmark combina procesamiento de listas enlazadas, operaciones ma-
triciales, una máquina de estados finitos y cálculo de CRC, con datos generados en tiempo
de ejecución para evitar que el compilador pueda precomputar resultados estáticos.
LasreglasdeejecucióndeCoreMarkexigenqueelprogramaseejecutedurantealmenos10
segundos para que los resultados sean válidos, y se recomienda realizar múltiples ejecuciones
y reportar el promedio junto con los parámetros de compilación utilizados. Además de la
puntuación absoluta, es habitual informar de la métrica normalizada CoreMark/MHz, que
se obtiene dividiendo el resultado por la frecuencia efectiva y permite comparar la eficiencia
arquitectural independientemente de la frecuencia de reloj del sistema.
9.2.14. Identificación de la brecha en la literatura
A pesar de la proliferación de implementaciones RISC-V sobre FPGA descritas en la lite-
ratura, el análisis crítico de los trabajos revisados permite identificar varias limitaciones que
dificultanextraerconclusionessólidassobrelostrade-offsrealesentrearquitecturasmonociclo
y pipeline de procesadores RV32I/RV32IM en FPGAs de uso educativo. (Goh & Uttraphan,
2024; Heinz et al., 2019)
Ausencia de comparaciones controladas directas En la mayoría de estudios se im-
plementa una única microarquitectura por trabajo, sin disponer de versiones monociclo y
segmentada del mismo diseño evaluadas bajo el mismo flujo de síntesis y en la misma FPGA.
(Goh & Uttraphan, 2024) Por ejemplo, Goh y Uttraphan (2024) presentan un procesador
RV32I de ciclo único sobre FPGA Intel, mientras que Wei et al. (2024) describen un procesa-
dor RV32I pipeline de cinco etapas sobre Artix-7, pero ninguno de los dos trabajos compara
directamente ambas variantes del mismo núcleo bajo condiciones experimentales idénticas.
Comoconsecuencia,losresultadosdedistintosartículosnosondirectamentecomparables:
suelen diferir en la ISA exacta, en las optimizaciones microarquitecturales adoptadas, en la
experiencia del equipo de diseño y en las herramientas y versiones de síntesis utilizadas, entre
otros factores.
Heterogeneidad de plataformas FPGA Otra limitación relevante es la diversidad de
plataformas utilizadas: algunos trabajos emplean FPGAs Xilinx Spartan-7 o Artix-7, otros
usandispositivosInteldedistintasfamilias,cadaunaconarquitecturasinternasycapacidades
distintas.(Heinz et al., 2019; Wei et al., 2024) Esta heterogeneidad implica que frecuencias
máximas reportadas en distintas familias FPGA no pueden interpretarse de forma directa
como evidencia de mejoras atribuibles exclusivamente al uso de pipeline, ya que parte de
36

la diferencia puede deberse a la tecnología y arquitectura del dispositivo subyacente.(Chu,
2011)
Protocolos de medición inconsistentes Los estudios revisados muestran una notable
variación en los protocolos de medición y en las métricas reportadas.(Heinz et al., 2019;
Wei et al., 2024) Algunos trabajos utilizan CoreMark, otros se basan en Dhrystone u otros
benchmarks específicos, mientras que en ciertos casos solo se informa de la frecuencia máxima
odeunCPImediosinacompañarlodeunacargadetrabajoclaramentedefinidanidemétricas
normalizadas como CoreMark/MHz.(Arm Limited, 2022; EEMBC, n.d.)
Asimismo, las opciones de compilación y el nivel de detalle en la documentación de las
condiciones de prueba difieren entre artículos, lo que dificulta integrar cuantitativamente
resultados de distintas fuentes para extraer conclusiones robustas sobre los trade-offs arqui-
tecturales.(Heinz et al., 2019)
Ausencia de evidencia específica para DE1-SoC en contexto educativo Aunque
la placa DE1-SoC basada en Intel Cyclone V es muy utilizada en entornos docentes de
arquitectura de computadores, los trabajos que reportan resultados específicos para esta
plataforma son escasos.(Wei et al., 2024) Si bien Goh y Uttraphan (2024) aportan métricas
de síntesis para un procesador RV32I monociclo sobre FPGA Intel, su trabajo no especifica
el modelo de placa ni evalúa una variante segmentada del mismo núcleo, por lo que no es
posible extraer de él una comparación controlada directa aplicable a la DE1-SoC.
EstodejaadocenteseinvestigadoresquetrabajanconDE1-SoCsindatosempíricosdirec-
tamente comparables que les ayuden a valorar, en condiciones controladas, si la complejidad
adicional de una implementación pipeline RV32IM se justifica frente a un diseño monociclo
en términos de rendimiento y uso de recursos en esa plataforma concreta.
9.2.15. Conclusiones del estado del arte
El análisis de la literatura muestra que existen múltiples implementaciones monociclo y
pipeline de procesadores RISC-V sobre FPGA, con resultados de rendimiento cuantificados
en términos de frecuencia máxima, CPI efectivo y, en algunos casos, CoreMark/MHz.(Goh
& Uttraphan, 2024; Heinz et al., 2019; Wei et al., 2024) En conjunto, los trabajos revisados
sitúan a los núcleos RV32I monociclo de referencia en frecuencias del orden de decenas de
MHz y CPI igual a 1, mientras que las microarquitecturas segmentadas de cinco etapas
alcanzan frecuencias sensiblemente superiores y CPI efectivos algo mayores que 1 debido a
los hazards, a la vez que demuestran mejoras claras en CoreMark/MHz cuando se aplican
37

técnicas adecuadas de resolución de dependencias.(Heinz et al., 2019; Patterson & Hennessy,
2017)
Sin embargo, no se ha identificado en la literatura un estudio que compare de forma
controlada una arquitectura monociclo y una arquitectura pipeline del mismo procesador
RV32IM implementadas en la misma FPGA bajo un protocolo de medición homogéneo, lo
que impide extraer conclusiones directas sobre los trade-offs reales entre ambas opciones en
un entorno educativo específico como la DE1-SoC.(Goh & Uttraphan, 2024; Heinz et al.,
2019)
| A partir | de esta revisión | se  | destacan | cinco | brechas principales: |     |     |     |     |
| -------- | ---------------- | --- | -------- | ----- | -------------------- | --- | --- | --- | --- |
(i) Brecha metodológica: Al no implementarse y evaluarse de forma conjunta ambas
microarquitecturas del mismo núcleo bajo condiciones experimentales idénticas.
| (ii)   |                        |     |     | Debida | a la escasez | de datos detallados |     | y compara- |     |
| ------ | ---------------------- | --- | --- | ------ | ------------ | ------------------- | --- | ---------- | --- |
| Brecha | plataforma-específica: |     |     |        |              |                     |     |            |     |
tivos para la FPGA Intel Cyclone V presente en la tarjeta DE1-SoC.
| (iii)  |                   |     |     |           | Reflejada | en la heterogeneidad |     | de  | bench- |
| ------ | ----------------- | --- | --- | --------- | --------- | -------------------- | --- | --- | ------ |
| Brecha | en los protocolos |     | de  | medición: |           |                      |     |     |        |
marks, métricas y metodologías de verificación empleadas, que dificulta la comparación
| directa | entre estudios.(Heinz |         | et     | al., 2019) |            |             |      |       |     |
| ------- | --------------------- | ------- | ------ | ---------- | ---------- | ----------- | ---- | ----- | --- |
| (iv)    |                       |         | Muchos | trabajos   | se limitan | al conjunto | base | RV32I | sin |
| Brecha  | a nivel               | de ISA: |        |            |            |             |      |       |     |
incorporar la extensión M, pese a su relevancia en aplicaciones embebidas. (Goh &
| Uttraphan, | 2024; RISC-V |     | Foundation, | 2019) |     |     |     |     |     |
| ---------- | ------------ | --- | ----------- | ----- | --- | --- | --- | --- | --- |
(v) Brecha de herramientas docentes: No existe, para la plataforma DE1-SoC, un mó-
dulo de visualización del estado interno del pipeline RV32IM integrado directamente
sobre FPGA y orientado al uso en cursos de arquitectura de computadores, a dife-
rencia de los simuladores software revisados que operan desconectados del hardware
| real.(Harris | & Harris, | 2021; | Heinz | et al., | 2019) |     |     |     |     |
| ------------ | --------- | ----- | ----- | ------- | ----- | --- | --- | --- | --- |
El presente proyecto se propone abordar estas brechas mediante una comparación expe-
rimental controlada entre versiones monociclo y pipeline de un mismo procesador RV32IM,
implementadas sobre la FPGA de la DE1-SoC y evaluadas con protocolos de verificación y
benchmarking claramente definidos, con el objetivo de aportar evidencia cuantitativa y re-
producible sobre los trade-offs entre ambas arquitecturas, y complementando ese aporte con
un módulo de visualización orientado a la enseñanza de arquitectura de computadores.
38

| 10.   | Marco        | conceptual |                 |     |     |
| ----- | ------------ | ---------- | --------------- | --- | --- |
| 10.1. | Arquitectura |            | de computadores |     |     |
La arquitectura de computadores es la rama de la ingeniería informática que estudia la
estructura y el comportamiento interno de los sistemas de procesamiento digital, incluyendo
la organización del procesador, la memoria y los dispositivos de entrada/salida, así como
la interfaz hardware-software que proporciona el conjunto de instrucciones. En particular,
describe cómo se organizan el camino de datos, la unidad de control, la jerarquía de memo-
ria y los mecanismos de comunicación con el exterior para ejecutar programas de manera
| eficiente.(Patterson |     | & Hennessy, | 2017) |     |     |
| -------------------- | --- | ----------- | ----- | --- | --- |
En el contexto de este proyecto, la arquitectura determina cómo se estructuran e inter-
conectan los componentes del procesador RISC-V RV32IM implementado en FPGA, tanto
en su versión de ciclo único como en la versión segmentada de cinco etapas, condicionando
el rendimiento, el uso de recursos y la complejidad de verificación.
| 10.2. | Instruction |     | Set Architecture |     | (ISA) |
| ----- | ----------- | --- | ---------------- | --- | ----- |
La Instruction Set Architecture (ISA) es el conjunto formal de instrucciones, formatos de
codificación binaria, comportamiento semántico y modelo de programación que un procesa-
dor expone al software. Actúa como interfaz entre hardware y software para compiladores,
sistemas operativos y programadores, definiendo qué operaciones puede ejecutar el procesa-
dor, qué registros y modos de direccionamiento están disponibles y cómo se representan los
datos, pero no cómo se implementan internamente estas operaciones.(Patterson & Hennessy,
| 2017; Waterman |             | & Asanović, | 2019)     |                      |     |
| -------------- | ----------- | ----------- | --------- | -------------------- | --- |
| Es             | fundamental | distinguir  | entre ISA | y microarquitectura: |     |
ISA (qué): Especifica el conjunto de instrucciones, los registros visibles al programa-
dor, el formato de codificación y la semántica de cada operación. Por ejemplo, la ISA
RV32IM define una instrucción MUL rd, rs1, rs2 que multiplica los contenidos de
|     | y   | y almacena | el resultado | en rd. |     |
| --- | --- | ---------- | ------------ | ------ | --- |
| rs1 | rs2 |            |              |        |     |
Microarquitectura (cómo): Describe la organización interna del procesador que im-
plementa esa ISA: estructura del datapath, presencia o no de pipeline, número y tipo
de unidades funcionales, técnicas de forwarding, manejo de hazards, etc. Diferentes mi-
croarquitecturas pueden ejecutar la misma ISA con trade-offs distintos de rendimiento,
| área | y consumo. |     |     |     |     |
| ---- | ---------- | --- | --- | --- | --- |
39

| 10.3.   | RISC-V |        | y    | extensión    |     | M (RV32IM) |     |
| ------- | ------ | ------ | ---- | ------------ | --- | ---------- | --- |
| 10.3.1. |        | RISC-V | como | arquitectura |     | abierta    |     |
RISC-V es una arquitectura de conjunto de instrucciones abierta, libre de regalías y
modular, basada en principios RISC, que define un conjunto base mínimo y un conjunto de
extensiones estándar que se pueden combinar según las necesidades de cada implementación.
Para enteros de 32 bits, el conjunto base RV32I ofrece 47 instrucciones distintas que abarcan
operaciones aritméticas y lógicas, cargas y almacenamientos, comparaciones y control de
flujo, y está diseñado para ser suficiente como objetivo de compilador en sistemas operativos
| modernos.(Waterman |     |     | &   | Asanović, | 2019) |     |     |
| ------------------ | --- | --- | --- | --------- | ----- | --- | --- |
Sobre este núcleo se definen extensiones opcionales identificadas por letras, como la ex-
tensión M para multiplicación y división enteras, la extensión A para operaciones atómicas,
las extensiones F y D para punto flotante en simple y doble precisión, y la extensión C para
| instrucciones |     | comprimidas   |     | de 16  | bits,    | entre otras. |                |
| ------------- | --- | ------------- | --- | ------ | -------- | ------------ | -------------- |
| 10.3.2.       |     | Configuración |     | RV32IM | empleada |              | en el proyecto |
La configuración RV32IM combina el conjunto base entero RV32I con la extensión están-
dar M de multiplicación y división. En RV32I se incluyen, entre otras, instrucciones aritmé-
ticas y lógicas sobre registros (por ejemplo, ADD, SUB, AND, OR, XOR), desplazamientos (SLL,
SRL, SRA), comparaciones (SLT, SLTU), cargas y almacenamientos de distintos tamaños (LB,
LH, LW, SB, SH, SW), saltos condicionales (BEQ, BNE, BLT, BGE), saltos incondicionales (JAL,
JALR) y operaciones inmediatas como ADDI, u ORI.(Waterman & Asanović, 2019)
ANDI
La extensión M añade ocho instrucciones de multiplicación y división de enteros, definidas
para operandos de ancho XLEN (32 bits en RV32): MUL, MULH, MULHU, MULHSU, DIV, DIVU,
y REMU.
REM
MUL rd, rs1, rs2: realiza una multiplicación entero por entero y escribe en rd los
|     | XLEN | bits | menos | significativos | del | producto. |     |
| --- | ---- | ---- | ----- | -------------- | --- | --------- | --- |
MULH, MULHU y MULHSU: devuelven los XLEN bits más significativos del producto para
combinaciones signed×signed, unsigned×unsigned y signed×unsigned, respectivamen-
te.
DIV, DIVU: realizan división entera signed y unsigned, redondeando hacia cero.
REM, REMU: proporcionan el resto de la división correspondiente, con reglas específicas
|     | para | división | por | cero y casos | de  | overflow. |     |
| --- | ---- | -------- | --- | ------------ | --- | --------- | --- |
40

| 10.4.   | Pipeline   |     | de  | procesadores |     |     |     |     |     |     |
| ------- | ---------- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- |
| 10.4.1. | Definición |     | y   | etapas       |     |     |     |     |     |     |
El pipeline es una técnica de organización microarquitectural que divide la ejecución de
instrucciones en etapas secuenciales, de modo que varias instrucciones puedan encontrarse
simultáneamente en distintas fases de ejecución, explotando paralelismo temporal para au-
mentar el throughput del procesador. En una arquitectura RISC clásica de cinco etapas,
habitual en diseños MIPS y RISC-V, las fases son: búsqueda de instrucción, decodificación,
ejecución, acceso a memoria y escritura de resultados.(Harris & Harris, 2021; Patterson &
| Hennessy, | 2017)      |         |     |             |          |         |      |     |     |     |
| --------- | ---------- | ------- | --- | ----------- | -------- | ------- | ---- | --- | --- | --- |
|           | Las etapas | típicas | de  | un pipeline | de cinco | niveles | son: |     |     |     |
IF (Instruction Fetch): Obtención de la instrucción desde memoria de instrucciones
|     | usando | el contador |     | de programa | (PC) | y cálculo | del | siguiente | PC. |     |
| --- | ------ | ----------- | --- | ----------- | ---- | --------- | --- | --------- | --- | --- |
ID (Instruction Decode / Register Fetch): Decodificación de la instrucción, ex-
tracción de campos (opcode, registros fuente y destino, inmediatos) y lectura de ope-
|     | randos | desde | el banco | de  | registros. |     |     |     |     |     |
| --- | ------ | ----- | -------- | --- | ---------- | --- | --- | --- | --- | --- |
Ejecución de operaciones aritméticas o lógicas en la ALU, cálculo de
|     | EX (Execute): |     |     |     |     |     |     |     |     |     |
| --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
direcciones efectivas para accesos a memoria y evaluación de condiciones de salto.
|     |     |         |     |          | Acceso a | la memoria |     | de datos | para instrucciones | de carga |
| --- | --- | ------- | --- | -------- | -------- | ---------- | --- | -------- | ------------------ | -------- |
|     | MEM | (Memory |     | Access): |          |            |     |          |                    |          |
y almacenamiento; el resto de instrucciones atraviesan esta etapa sin operación sobre
memoria.
WB (Write Back): Escritura del resultado en el banco de registros para las instruc-
|     | ciones | que actualizan |     | un  | registro destino. |     |     |     |     |     |
| --- | ------ | -------------- | --- | --- | ----------------- | --- | --- | --- | --- | --- |
Entre cada par de etapas se insertan registros interetapa que almacenan señales de datos
y de control de una instrucción mientras avanza por el pipeline, aislando temporalmente las
etapas y permitiendo que cada una opere sobre una instrucción diferente en cada ciclo.
10.4.2. Ecuación de rendimiento y comparación monociclo vs. pipeline
El tiempo de ejecución de un programa puede expresarse mediante la ecuación clásica de
rendimiento:
|     |     |     |     | Tiempo | =   | ×CPI×T |     |       |     |     |
| --- | --- | --- | --- | ------ | --- | ------ | --- | ----- | --- | --- |
|     |     |     |     |        |     | N      |     | ,     |     |     |
|     |     |     |     |        | CPU | instr  |     | ciclo |     |     |
donde es el número de instrucciones ejecutadas, CPI el número medio de ciclos por
N
instr
instrucción y T el tiempo de ciclo de reloj.(Patterson & Hennessy, 2017) A partir de esta
ciclo
41

| relación, | el throughput |     | puede      | escribirse | como: |           |       |
| --------- | ------------- | --- | ---------- | ---------- | ----- | --------- | ----- |
|           |               |     |            |            | N     | f         |       |
|           |               |     | Throughput | =          | instr | = reloj = | ×IPC, |
f
|     |     |     |     |     | Tiempo | CPI | reloj |
| --- | --- | --- | --- | --- | ------ | --- | ----- |
CPU
donde = 1/T es la frecuencia de reloj e IPC es el número medio de instrucciones
f
|             | reloj | ciclo  |     |     |     |     |     |
| ----------- | ----- | ------ | --- | --- | --- | --- | --- |
| completadas | por   | ciclo. |     |     |     |     |     |
En un procesador monociclo, el CPI ideal es igual a 1, ya que cada instrucción se completa
en un solo ciclo, pero el tiempo de ciclo debe dimensionarse según el camino crítico más largo,
que normalmente incluye todas las operaciones necesarias para la instrucción más lenta del
conjunto. En un procesador con pipeline de cinco etapas, el objetivo es mantener un CPI
cercano a 1 en ausencia de hazards, mientras que el tiempo de ciclo se reduce al estar limitado
por la etapa individual más lenta en lugar de por toda la ruta de datos combinacional, lo que
permite aumentar la frecuencia y, por tanto, el throughput efectivo.
En la práctica, los hazards de datos, de control y estructurales incrementan el CPI por
encima del ideal y reducen la ganancia teórica frente al monociclo, de modo que los incre-
mentos observados de throughput suelen situarse entre un factor aproximado de 2 y 4 para
pipelines de cinco etapas bien diseñados, según la carga de trabajo y las técnicas de resolución
de hazards aplicadas. En este proyecto, la hipótesis de trabajo es que la microarquitectura
pipeline RV32IM implementada en FPGA alcanzará un throughput superior al del diseño
monociclo correspondiente, gracias a una frecuencia de operación más alta que compense el
| posible | aumento | de  | CPI debido   | a los | hazards.        |     |     |
| ------- | ------- | --- | ------------ | ----- | --------------- | --- | --- |
| 10.5.   | Hazards |     | en pipelines |       | de procesadores |     |     |
Los hazards son situaciones que impiden la progresión ideal del pipeline y obligan a intro-
ducirmecanismosdedetecciónyresoluciónparamantenerlacorrecciónfuncional;suefectoes
aumentar el CPI efectivo al provocar ciclos de espera o vaciados parciales del pipeline.(Harris
| & Harris, | 2021; | Patterson | &       | Hennessy, | 2017) |     |     |
| --------- | ----- | --------- | ------- | --------- | ----- | --- | --- |
| 10.5.1.   | Tipos | de        | hazards |           |       |     |     |
Un hazard de datos aparece cuando una instrucción necesita un ope-
| Hazards | de  | datos |     |     |     |     |     |
| ------- | --- | ----- | --- | --- | --- | --- | --- |
rando que todavía no ha sido escrito en el banco de registros por una instrucción previa, lo
que puede ocurrir con dependencias verdaderas de tipo read-after-write (RAW). En pipelines
sencillos in-order, las dependencias write-after-read (WAR) y write-after-write (WAW) no se
manifiestan, ya que las escrituras y lecturas se ordenan de manera determinista.(Patterson
| & Hennessy, | 2017) |     |     |     |     |     |     |
| ----------- | ----- | --- | --- | --- | --- | --- | --- |
42

Entre las técnicas de resolución, el forwarding, o bypassing, permite reenviar resultados
desde etapas posteriores del pipeline, como EX/MEM o MEM/WB, directamente a las entra-
das de la ALU, evitando esperar a que el valor sea escrito en el banco de registros. Cuando el
reenvío no es suficiente, por ejemplo en ciertos patrones de load-use, la unidad de detección
de hazards inserta burbujas mediante stalling hasta que el dato está disponible, manteniendo
la corrección funcional a costa de un aumento del CPI.(Najjar et al., 2018)
Hazards estructurales Los hazards estructurales se producen cuando dos o más instruc-
ciones intentan usar simultáneamente un recurso hardware que no puede atenderlas a la vez,
como una memoria o una unidad funcional compartida. Una forma habitual de evitarlos en
procesadores RISC es emplear arquitecturas de tipo Harvard con memorias separadas de
instrucciones y datos, reduciendo la probabilidad de conflicto entre la etapa IF y la etapa
MEM; alternativamente, se pueden introducir mecanismos de arbitraje o stalling cuando el
recurso está ocupado.(Chu, 2011)
Hazards de control Los hazards de control aparecen cuando el flujo de instrucciones
depende del resultado de un salto o branch que aún no se ha resuelto, de modo que las ins-
trucciones ya presentes en el pipeline pueden no pertenecer al camino correcto de ejecución.
Si no se aplica ninguna técnica de mitigación, la resolución de un salto puede requerir des-
cartar varias instrucciones ya en el pipeline, introduciendo una penalización en ciclos cada
vez que se toma un branch.(Harris & Harris, 2021; Patterson & Hennessy, 2017)
Para reducir este efecto, se emplean técnicas como la predicción de saltos, como por
ejemplo, esquemas sencillos de predict-not-taken o predictores basados en contadores de sa-
turación, así como la resolución temprana de branches en etapas anteriores del pipeline, con
el objetivo de minimizar el número de ciclos perdidos por saltos mal predichos.(Najjar et al.,
2018)
En ISAs modernas como RISC-V no se utilizan branch delay slots, a diferencia de lo que
ocurría en algunos diseños MIPS clásicos, de modo que la lógica de control del pipeline debe
encargarse explícitamente de anular las instrucciones especulativas cuando la predicción es
incorrecta.(Waterman & Asanović, 2019)
10.5.2. Impacto de los hazards en el CPI
Desde el punto de vista del rendimiento, los hazards elevan el CPI efectivo por encima
del valor ideal de 1, al introducir ciclos adicionales en los que el pipeline no completa nuevas
instrucciones. Sin técnicas de resolución, la frecuencia de stalls y vaciados puede hacer que
43

la ganancia de throughput respecto a un diseño monociclo se reduzca de forma significativa
o incluso se anule en ciertos patrones de ejecución.(Patterson & Hennessy, 2017)
La literatura muestra que la combinación de forwarding bien diseñado, stalling selectivo
y un tratamiento cuidadoso de los saltos permite mantener el CPI relativamente próximo a 1
para muchas cargas de trabajo, preservando las ventajas del pipeline respecto al monociclo,
especialmente cuando se acompaña de una frecuencia de reloj superior.(Najjar et al., 2018;
| Yi      | et al., | 2020)              |     |     |      |       |        |     |     |     |     |
| ------- | ------- | ------------------ | --- | --- | ---- | ----- | ------ | --- | --- | --- | --- |
| 10.5.3. |         | Field-Programmable |     |     | Gate | Array | (FPGA) |     |     |     |     |
Una FPGA es un circuito integrado reprogramable por el usuario tras la fabricación,
formado por bloques lógicos configurables, recursos de memoria embebida y una red de in-
terconexión programable. Estos dispositivos permiten implementar arquitecturas digitales
complejas, como procesadores, a partir de descripciones en lenguajes de hardware y herra-
| mientas |     | de síntesis | y place&route.(Chu, |      |            | 2011) |     |     |     |     |     |
| ------- | --- | ----------- | ------------------- | ---- | ---------- | ----- | --- | --- | --- | --- | --- |
| 10.5.4. |     | Componentes |                     | FPGA | relevantes |       |     |     |     |     |     |
Desde el punto de vista de este proyecto, los recursos más relevantes de una FPGA son:
|     |      |          |     |          | Bloques |     | lógicos configurables |     | que implementan |     | funciones |
| --- | ---- | -------- | --- | -------- | ------- | --- | --------------------- | --- | --------------- | --- | --------- |
|     | LUTs | (Look-Up |     | Tables): |         |     |                       |     |                 |     |           |
booleanas de varias entradas; el número disponible condiciona la capacidad lógica total
|     | del | dispositivo. |     |     |     |     |     |     |     |     |     |
| --- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Flip-flops (FFs): Elementos de almacenamiento secuencial utilizados para registrar
señales y construir registros y máquinas de estados; los pipelines tienden a requerir más
flip-flops que los diseños monociclo debido a los registros interetapa.
|     |         |     |          |        |     |       | Bloques | de memoria | dedicados | utilizados | para |
| --- | ------- | --- | -------- | ------ | --- | ----- | ------- | ---------- | --------- | ---------- | ---- |
|     | Memoria |     | embebida | (Block |     | RAM): |         |            |           |            |      |
implementarmemoriasdeinstrucciones,dedatosyestructurascomobancosderegistros
|     | de  | forma más | eficiente | que | con | LUTs.(Intel | Corporation, |     | 2016) |     |     |
| --- | --- | --------- | --------- | --- | --- | ----------- | ------------ | --- | ----- | --- | --- |
Bloques DSP: Unidades aritméticas dedicadas, optimizadas para operaciones de mul-
tiplicación y acumulación, que resultan especialmente útiles para implementar de forma
eficiente instrucciones de la extensión M de RISC-V.(Intel Corporation, 2018)
| 10.5.5. |     | FPGA | DE1-SoC |     | (Cyclone | V   | 5CSEMA5F31C6) |     |     |     |     |
| ------- | --- | ---- | ------- | --- | -------- | --- | ------------- | --- | --- | --- | --- |
La placa DE1-SoC emplea un dispositivo Intel Cyclone V SoC modelo 5CSEMA5F31C6,
que integra lógica programable y un subsistema de procesador ARM Cortex-A9. Según las es-
pecificacionesdelfabricante,estedispositivoofreceaproximadamente85000elementoslógicos
44

programables, 4450 Kbits de memoria embebida y bloques especializados para operaciones
DSP.(Intel Corporation, 2016; Terasic Technologies, 2013) Estos recursos permiten imple-
mentar procesadores suaves (softcores) como el RISC-V RV32IM junto con las memorias de
instrucciones y datos necesarias en el propio tejido de la FPGA.
En este proyecto se utiliza el flujo de diseño proporcionado por Intel Quartus Prime
para sintetizar, implementar y analizar las versiones monociclo y pipeline del procesador
sobre la FPGA de la DE1-SoC, aprovechando los informes de utilización de recursos y de
frecuencia máxima para cuantificar el uso de LUTs, registros, memoria y bloques DSP.(Intel
Corporation, 2016)
10.6. SystemVerilog y diseño RTL
SystemVerilog es un lenguaje de descripción de hardware que unifica capacidades de dise-
ño,especificaciónyverificación,extendiendoVerilogcontiposdedatosmásricos,mecanismos
orientados a objetos y construcciones específicas para verificación como assertions y cober-
tura. El estándar IEEE 1800-2017 define la sintaxis y semántica de SystemVerilog, e indica
que el lenguaje soporta modelado de hardware a nivel comportamental, de transferencia de
registros (RTL) y de puertas, así como la escritura de testbenches con técnicas de verificación
avanzada.(«IEEE Standard for SystemVerilog (IEEE 1800-2017)», 2017)
10.6.1. Nivel RTL
En el nivel de transferencia de registros (RTL), el diseño se describe en términos de
registros y de las transferencias de datos entre ellos sincronizadas por señales de reloj, es-
pecificando el comportamiento ciclo a ciclo sin detallar la implementación física a nivel de
puertas individuales. Este nivel de abstracción es el habitual para describir procesadores y
otros bloques complejos de hardwaredigital, yaque permite capturar claramente el datapath,
la unidad de control y las interfaces, manteniendo la compatibilidad con las herramientas de
síntesis para FPGA y ASIC.(Chu, 2011)
10.6.2. Proceso de síntesis sobre FPGA
El flujo típico de implementación de un diseño RTL en FPGA consta de varias etapas. En
primer lugar, el comportamiento del procesador se describe mediante código SystemVerilog a
nivel RTL, incluyendo el camino de datos y la lógica de control para las versiones monociclo
y pipeline del núcleo RV32IM. A continuación, la herramienta de síntesis traduce la descrip-
ción RTL a una netlist de recursos específicos de la FPGA, como LUTs, flip-flops, bloques
45

de memoria y bloques DSP, aplicando optimizaciones según las restricciones de tiempo y
| área.(Chu, | 2011) |     |     |     |
| ---------- | ----- | --- | --- | --- |
Posteriormente, las fases de place & route colocan físicamente los recursos lógicos en el
dispositivo y determinan las rutas de interconexión entre ellos, respetando las restricciones
de temporización establecidas por el diseñador. Finalmente, el análisis estático de temporiza-
ción (Static Timing Analysis, STA) evalúa todos los caminos de datos relevantes y calcula la
frecuencia máxima de operación f que el diseño puede alcanzar sin violar las restricciones
max
de tiempo de establecimiento y hold, proporcionando una medida objetiva del límite de fre-
cuencia para cada implementación.(«IEEE Standard for SystemVerilog (IEEE 1800-2017)»,
| 2017; Intel | Corporation, | 2016)      |                |           |
| ----------- | ------------ | ---------- | -------------- | --------- |
| 10.7.       | Verificación | funcional  | y suites       | de prueba |
| 10.7.1.     | riscv-tests  | como suite | de conformidad |           |
La suite riscv-tests, mantenida por la comunidad RISC-V, proporciona conjuntos de
pruebas dirigidos para verificar la conformidad de implementaciones de la ISA a nivel de
instrucciones. Incluye, entre otros, grupos de tests para el conjunto base entero en modo
usuario y para la extensión M de multiplicación y división, implementados como programas
en ensamblador que ejercitan sistemáticamente las instrucciones correspondientes.(RISC-V
| Foundation, | 2019) |     |     |     |
| ----------- | ----- | --- | --- | --- |
Cada test ejecuta una secuencia de instrucciones y almacena resultados en ubicaciones de
memoria o registros previamente acordadas; el test se considera superado si, al finalizar la
ejecución, estos valores coinciden con los resultados esperados definidos en el propio código
| de prueba.(lowRISC, |     | 2019) |     |     |
| ------------------- | --- | ----- | --- | --- |
46

| 11. | Presupuesto |     |     |
| --- | ----------- | --- | --- |
Este proyecto de pregrado no cuenta con financiación externa ni interna específica aso-
| ciada, por | lo que el presupuesto | asignado | es igual a $0. |
| ---------- | --------------------- | -------- | -------------- |
47

Referencias
Analog Devices. (2023). CoreMark® user’s guide for ADuCM3027/ADuCM3029 (Applica-
tionnoteN.oEE-389).AnalogDevices.https://www.analog.com/media/en/technical-
documentation/application-notes/EE-389.pdf
Anjana, K. M., Anusha, S. B., Dikshitha, U., & Shilpa, V. (2025). Implementation of RISC-
V Single Cycle Core. International Journal of Advanced Research in Computer and
Communication Engineering, 14(1).
Arm Limited. (2022). CoreMark benchmarking for ARM Cortex processors (Application no-
te). Arm Limited. https://documentation.arm.com/
Chu, P. P. (2011). FPGA Prototyping by SystemVerilog Examples. Wiley.
cocotb contributors. (2019). cocotb – Coroutine based cosimulation library for writing VHDL
and Verilog testbenches in Python [Accessed 2026-03-01].
EEMBC. (2009). CoreMark – CPU Benchmark [Embedded Microprocessor Benchmark Con-
sortium].
EEMBC. (n.d.). CoreMark® – Embedded microprocessor benchmark [Accessed 2026-03-20].
Goh, J. K., & Uttraphan, C. (2024). An Enhanced UTHM RISC-V Processor Core Archi-
tecture Implemented on FPGA. Evolution in Electrical and Electronic Engineering,
5(2), 32-41. https://doi.org/10.30880/eeee.2024.05.02.005
Harris, S. L., & Harris, D. M. (2021). Digital Design and Computer Architecture: RISC-V
Edition. Morgan Kaufmann.
Heinz,C.,Lavan,Y.,Hofmann,J.,&Koch,A.(2019).ACatalogandIn-HardwareEvaluation
of Open-Source Drop-In Compatible RISC-V Softcore Processors. Proceedings of the
2019 29th International Conference on Field-Programmable Logic and Applications
(FPL), 153-159. https://doi.org/10.1109/FPL.2019.00032
IEEE Standard for SystemVerilog (IEEE 1800-2017). (2017). IEEE Standards Association.
Intel Corporation. (2016). Cyclone V Device Handbook: Volume 1: Device Interfaces and
Integration.
Intel Corporation. (2018). Variable-Precision DSP Block in Cyclone® V Devices. Application
note. https://www.intel.com/content/www/us/en/docs/programmable/683694/
current/variable-precision-dsp-block.html
Islam, M. A., Miyazaki, H., & Kise, K. (2020). RVCoreP-32IM: An Effective Architecture
to Implement mul/div Instructions for Five-Stage RISC-V Soft Processors. https:
//arxiv.org/abs/2010.16171
48

Lazzeri, E., et al. (2024). An Experimental Comparison of RISC-V Processors: Performance,
Power, Area and Security. https://research.utwente.nl/files/500563616/%20An_
Experimental_Comparison_of_RISC-V_Processors.pdf
Liu, Y., Ye, K., & Xu, C.-Z. (2021). Performance Evaluation of Various RISC Processor
Systems: A Case Study on ARM, MIPS and RISC-V. Cloud Computing – CLOUD
2021: 14th International Conference, Held as Part of the Services Conference Fede-
ration (SCF 2021), Virtual Event, December 10–14, 2021, Proceedings, 24-29. https:
//doi.org/10.1007/978-3-030-96326-2_5
lowRISC. (2019). riscv-compliance test suite (RV32I/RV32IM). GitHub. https://github.
com/lowRISC/riscv-compliance
Mnaaoui, S., Karray, F., & Masmoudi, N. (2018). Pipeline Hazards Resolution for a New
Programmable Processor. International Journal of Advanced Computer Science and
Applications, 9(10), 380-387. https://doi.org/10.14569/IJACSA.2018.091051
Murray, K. E., Petelin, O., Zhong, S., Wang, J. M., Eldafrawy, M., Legault, J.-P., & Betz,
V. (2020). VTR 8: High-performance CAD and customizable FPGA architecture mo-
delling. ACM Transactions on Reconfigurable Technology and Systems, 13(2), 1-55.
https://doi.org/10.1145/3388617
Najjar, H., Bourguiba, R., & Mouine, J. (2018). Pipeline Hazards Resolution for a New
Programmable Instruction Set RISC Processor. International Journal of Advanced
Computer Science and Applications, 9(10). https://doi.org/10.14569/IJACSA.2018.
091047
NRP. (2024). Performance-Optimised Design of the RISC-V Five-Stage Pipeline Processor.
International Journal of Advanced Computer Science and Applications (IJACSA),
15(2). https://doi.org/10.14569/IJACSA.2024.01502106
Patterson, D. A., & Hennessy, J. L. (2017). Computer Architecture: A Quantitative Approach
(6th). Morgan Kaufmann.
Percey, A. (2007, diciembre). Advantages of the Virtex-5 FPGA 6-Input LUT Architectu-
re (White paper N.o WP284 (v1.0)). Xilinx. https://www.bdtic.com/download/
XILINX/wp284.pdf
RISC-V Foundation. (2019). riscv-tests: RISC-V ISA tests. GitHub. https://github.com/
riscv/riscv-tests
Smith, J. E., & Pleszkun, A. R. (1988). Implementing Precise Interrupts in Pipelined Pro-
cessors. IEEE Transactions on Computers, 37(5), 562-573. https://doi.org/10.1109/
12.2207
Susithra, N., Kanna S, S., Karthik K, S., Raja T, N., Yaswant, V., & Rajalakshmi, K. (2024).
Analyzing AES Verification: A Comparative Study of UVM and Cocotb Approaches.
49

2024 International Conference on Smart Systems for Electrical, Electronics, Commu-
nication and Computer Engineering (ICSSEECC), 478-482. https://doi.org/10.1109/
ICSSEECC61126.2024.10649439
TerasicTechnologies.(2013).DE1-SoCDevelopment andEducationKit.https://www.terasic.
com.tw/cgi-bin/page/archive.pl?Language=English&CategoryNo=167&No=836
Wall, D. W. (1991). Limits of Instruction-Level Parallelism (inf. téc. N.o WRL Research
Report 91/15). Digital Equipment Corporation, Western Research Laboratory. https:
//www.hpl.hp.com/techreports/Compaq-DEC/WRL-91-15.pdf
Waterman, A., & Asanović, K. (2019). The RISC-V Instruction Set Manual, Volume I: Un-
privileged ISA, Version 2.2. RISC-V Foundation.
Wei, P. C., Jambek, A. B., Baskara Dass, S., Lim, T. W., Laudis, L., Yadlapati, A., Udari,
G. C., & Rama, S. R. B. (2024). Performance Evaluation of RISC-V Microcontroller
System on FPGA: A Study of the NEORV32 Core. International Journal of Integrated
Engineering, 16(1), 312-317. https://penerbit.uthm.edu.my/ojs/index.php/ijie/
article/view/16362
Xilinx. (2014). 7 Series DSP48E1 Slice User Guide. User guide. https://docs.amd.com/v/
u/en-US/ug479_7Series_DSP48E1
Xilinx. (2020). 7 Series FPGAs Memory Resources: User Guide. User guide.
Yi, L., Li, C., & Guo, J. (2020). CPI for Runtime Performance Measurement: The Good,
the Bad, and the Ugly. IEEE International Symposium on Workload Characterization
(IISWC 2020), 15-25. https://doi.org/10.1109/IISWC50251.2020.00011
50
