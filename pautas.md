# Pautas y Recomendaciones de los Docentes (Revisión Proyecto de Grado)

Este documento recopila las observaciones, correcciones metodológicas, sugerencias técnicas de hardware y acuerdos establecidos durante la sesión de revisión del documento de grado sobre microarquitecturas RISC-V (monociclo y segmentada) en FPGA.

---

## 1. Redacción, Terminología y Estilo

* **Definición de conceptos clave:** Incluir definiciones claras al introducir términos técnicos importantes (por ejemplo, *Hazard* / riesgos de datos o control), validando siempre su pertinencia con el profesor Carlos.
* **Traducción de anglicismos:** Evitar el uso innecesario de palabras en inglés cuando existan equivalentes claros en español:
  * Reemplazar *testbenches* por **"bancos de pruebas"**.
  * Reemplazar *throughput* por **"desempeño"** (se puede escribir *desempeño (throughput)* en su primera mención si se considera necesario).
* **Expansión de acrónimos en objetivos:** No utilizar siglas sueltas en la redacción de los objetivos. Expandir "CPI" a **"ciclos por instrucción"** o escribir **"ciclos por instrucción (CPI)"**.
* **Cohesión entre párrafos y revisión del uso de IA:**
  * Evitar ambigüedades al cambiar de párrafo (por ejemplo, iniciar un párrafo nuevo diciendo *"Este estudio..."* cuando se venía hablando de una referencia externa confunde al lector sobre si se refiere al trabajo citado o al propio).
  * **Auditoría párrafo por párrafo:** Revisar cada párrafo del documento haciéndose las preguntas: *¿Para qué me sirve este párrafo? ¿Qué idea quiero sostener, apalancar o refutar con él?* Si no cumple un propósito claro, debe eliminarse.
  * **Filtro humano obligatorio:** Se permite utilizar herramientas de IA para detectar errores de ortografía o redacción, pero es indispensable realizar una lectura humana integral posterior para garantizar coherencia y asegurar que el contenido sea totalmente defendible.

---

## 2. Referencias Bibliográficas y Marco Teórico

* **Citar desde la primera mención:** Si se menciona una herramienta, suite o recurso externo por primera vez (como la suite *RISC-V Test* en los objetivos), se debe incluir inmediatamente su cita bibliográfica con el enlace web correspondiente, sin esperar hasta el final del documento.
* **Pertinencia de las fuentes ("¿Qué aporta?"):**
Es de las preguntas mas importantes, tener en cuenta siempre si el trabajo que se está mencionando tiene importancia y un aporte especifico al proyecto
  * **Eliminar trabajos con subconjuntos incompletos:** Dado que el proyecto propio implementa **RV32IM** (conjunto base completo más extensión de multiplicación), **no es relevante citar trabajos que implementen subconjuntos incompletos** (como núcleos de solo $23$ instrucciones), ya que generan inconsistencias y dudas en el lector.
  * **Comparación con RV32I:** Es válido compararse con implementaciones de solo **RV32I**, siempre y cuando implementen el conjunto base completo ($\approx 40$ instrucciones, teniendo en cuenta que para `ECALL` y `EBREAK` basta con una sola para detectar la finalización en entornos sin sistema operativo).
* **Coherencia entre lo citado y lo evaluado:**
  * No destacar métricas de trabajos previos (como *consumo de potencia* o *eficiencia energética*) si no se van a medir ni comparar en el proyecto propio, para no generar expectativas incumplidas. *(Nota: Aunque Quartus ofrece estimaciones de potencia, su inclusión es opcional y debe tratarse con cautela por su alta dependencia del hardware).*

---

## 3. Alcance, Plataforma y Métricas de Comparación

* **Delimitación de la plataforma FPGA:** Evitar generalizaciones como *"plataformas Intel FPGA"*, ya que abarca múltiples familias a las que no se tiene acceso. Especificar explícitamente que las métricas se obtienen sobre una única plataforma controlada (**tarjeta DE10-Lite / Cyclone V**) para evaluar en igualdad de condiciones ambas microarquitecturas.
* **Independencia tecnológica en las conclusiones ($F_{\max}$ vs. $CPI$):**
  * La **frecuencia máxima ($F_{\max}$)** depende directamente de la tecnología de la FPGA y de la longitud del camino crítico combinacional (por ejemplo, en una instrucción `LW`: memoria de instrucciones $\rightarrow$ banco de registros/ALU $\rightarrow$ memoria de datos $\rightarrow$ *Write Back*).
  * Se debe reportar la frecuencia obtenida en la DE10-Lite para contextualizar los resultados, **pero no basar las conclusiones principales de comparación en la frecuencia**, sino en métricas independientes de la tecnología como los **ciclos por instrucción ($CPI$)** y la utilización de recursos lógicos.
  * Separar claramente en el análisis qué resultados están ligados a la tarjeta (*board*) y cuáles son intrínsecos a la microarquitectura, garantizando que las conclusiones sigan siendo válidas y reproducibles en otras plataformas (ej. tarjetas Xilinx/Vivado).
* **Ejecución de benchmarks:** Verificar que todos los *benchmarks* mencionados en el documento (como *CoreMark*) sean realmente ejecutados y reportados en los resultados.
