# Evidencia de la implementación corregida

`synthesis_summary.json` identifica diez compilaciones nuevas, cinco por
arquitectura, con la huella RTL corregida. Cada réplica se comprobó mediante
el verificador de manifiestos del proyecto antes de copiar sus informes.
Las diez aprobaron el análisis nominal de temporización.

Se conservan informes de recursos, temporización, compilación y sensibilidad
VGA, junto con el archivo de entradas de cada réplica. Los bitstreams y
la totalidad de los informes de sensibilidad permanecen en los directorios
originales indicados en el resumen. Las huellas registradas permiten
comprobar su identidad. Este directorio no pretende ser una copia íntegra
de las bases de datos de Quartus.

`critical_paths` contiene tablas y recorridos completos extraídos del
proyecto ajustado con semilla cinco. El reloj del monociclo es la salida
de su PLL de 40 MHz y el de la segmentada es el reloj de entrada de 50 MHz.
Los informes corresponden al modelo lento de 1100 mV y 85 °C.

La evidencia de simulación se incorpora después de comprobar cada
ejecución. No se incluyen lecturas físicas de la revisión anterior como
resultados del RTL corregido. Las 50 observaciones previstas permanecen
pendientes hasta su captura real.
