# Revisión de las citas añadidas

Esta auditoría corresponde al desarrollo técnico archivado. El cuerpo de
la tesis conserva las citas del manual de la FPGA DE1-SoC y del ADV7123
para explicar la alineación de la salida; las especificaciones y el barrido
detallados se consultan en las notas técnicas, fuera del argumento principal.

Consulta: 2026-11-17. Se utilizan documentos del fabricante y ayuda oficial de
la herramienta. Las versiones de las referencias no se presentan como la
versión de Quartus utilizada para ejecutar el experimento, que fue 25.1std.0.

| Afirmación en el documento | Clave de bibliografía | Ubicación y comprobación |
|---|---|---|
| ADV7123, ocho bits superiores por canal y sincronismos desde FPGA al monitor | `Terasic2019DE1SoCManual` | Manual 2.0.4 para revisiones F/G, 2019-01-28, sección 3.6.6 y figura 3-22. Se leyó la copia `rv32im-pipeline-de1soc/DE1-SoC_User_manual_revf.pdf`; la página oficial de recursos confirma versión y fecha. |
| Establecimiento 0,2 ns y retención 1,5 ns a 3,3 V | `AnalogDevices2010ADV7123` | Rev. D, tabla 6, página impresa 8. No se utilizaron los valores de la tabla de 5 V. |
| Muestreo de datos y BLANK en flanco ascendente | `AnalogDevices2010ADV7123` | Tabla 8, página 10, descripciones de datos, BLANK y CLOCK. |
| Pulsos alto/bajo de 2,85 ns para grado de 140 MHz | `AnalogDevices2010ADV7123` | Tabla 6, página 8; requisito condicionado al grado, sin afirmar que ya se identificó o midió el componente instalado. |
| Representación de condiciones externas mediante restricciones de salida y modelo de placa | `Intel2024TimingAnalyzer` | Guía de Standard Edition, versión 18.1, secciones 2.3.5.2 y 2.3.6; la sección 2.3.6.1 describe anotación de retardos al cambiar el modelo. |
| `BOARD_MODEL_FAR_C` está expresado en faradios y admite Cyclone V | `Altera2017Settings` | Manual MNL-Q21005, 2017-05-08, sección 1.1.4 del portal. La ejecución con 25.1std.0 confirmó que la opción modifica los retardos. |
| Se necesita repetir la anotación al cambiar condiciones de carga | `AlteraCreateTimingNetlist` | Ayuda oficial de `create_timing_netlist`, descripción de `-force_dat`. Se contrastó con `-long_help` de la instalación 25.1std.0. |

El título, revisión y fecha de la hoja de datos proceden de su portada e
historial: Rev. D, julio de 2010. La referencia genérica de Terasic de 2013
ya existente no se sustituyó por el manual de 2019; se añadió una entrada
específica para evitar mezclar el producto y una edición concreta del manual.

Estas afirmaciones son propias del proyecto y no se atribuyen a esas fuentes:

- Presupuesto nominal de ±0,5 ns y escenarios de capacitancia 10/20 pF.
- Ecuaciones que combinan ese presupuesto con los requisitos del DAC.
- Registro de RGB, inversión del reloj y alineación de tres ciclos.
- Límites de latencia de un período y cero para H/V.
- Márgenes obtenidos, umbrales de sensibilidad y criterios de aceptación.
- Relación metodológica con los objetivos y límites de las observaciones.

Las fuentes no se citan como garantía de esos presupuestos, como prueba del
beneficio educativo de la consola ni como medición de los retardos reales.
Los resultados propios se enlazan a los CSV y manifiestos de esta evidencia.
