# -*- coding: utf-8 -*-
"""Banco v1.5 · M11 Almacén e inventarios. Casos propios en estilo calibrado (q41-q43).
Cálculos de kardex comprobados con Python; prácticas generales de almacén."""
from _h import MQ

QS = [
MQ('M11q41', 'El almacén de la Procuraduría Regional del Cesar valora sus elementos de consumo por costo promedio ponderado. Al comenzar el mes tenía 20 resmas de papel a $12.000 cada una, y luego entraron 30 resmas compradas a $13.000 cada una. Antes de cualquier salida, el auxiliar debe registrar en el kardex el nuevo costo unitario.',
   'Aplicando el método de costo promedio ponderado, el costo unitario que debe registrar el auxiliar es',
  ('$12.600, porque el valor total de las existencias ($630.000) se divide entre las 50 resmas', '(20 × 12.000 + 30 × 13.000) / 50 = 12.600.'),
  [('$12.500, porque se suman los dos precios unitarios y se dividen entre dos, sin importar las cantidades', 'Es un promedio simple; no pondera por cantidad.'),
   ('$13.000, porque el costo de las existencias se actualiza siempre al precio de la última compra realizada', 'Eso no es promedio ponderado.'),
   ('$12.000, porque el costo de las existencias se mantiene al precio de la primera compra hasta agotarla', 'Ese criterio corresponde a otro método.')],
  'Kardex: método de costo promedio ponderado', lib='', d=2, b=3, f='calculo', v=True,
  r='Promedio ponderado = valor total de existencias / unidades totales.'),

MQ('M11q42', 'La auxiliar del almacén de la Procuraduría Provincial de Aguachica revisa el consumo de tóner de la sede: en enero salieron 18 unidades, en febrero 22 y en marzo 26. Al cierre de marzo quedan 66 tóneres en existencia. El jefe le pregunta para cuántos meses alcanza lo que hay, si el consumo sigue igual al promedio del trimestre.',
   'Con base en el consumo promedio mensual del trimestre, la respuesta correcta es que las existencias de tóner alcanzan para',
  ('3 meses, porque el consumo promedio del trimestre es de 22 unidades al mes y 66 / 22 = 3', '(18 + 22 + 26) / 3 = 22; 66 / 22 = 3.'),
  [('unos 2,5 meses, porque se toma como referencia el consumo de marzo, que fue de 26 unidades', 'Usa solo el último mes, no el promedio.'),
   ('unos 3,7 meses, porque se toma como referencia el consumo de enero, que fue de 18 unidades', 'Usa solo el primer mes, no el promedio.'),
   ('1 mes, porque el consumo total del trimestre fue de 66 unidades, igual a las existencias', 'Compara con el total trimestral, no con el mensual.')],
  'Kardex: consumo promedio y cobertura de existencias', lib='', d=1, b=3, f='calculo', v=True,
  r='Cobertura = existencias / consumo promedio mensual.'),

MQ('M11q43', 'En el almacén de la Procuraduría Regional de La Guajira hay dos lotes del mismo desinfectante para las ventanillas: uno recibido en enero, que vence en junio, y otro recibido en abril, que vence en diciembre. El lote nuevo quedó adelante en el estante. Llega una orden de pedido firmada por 10 unidades.',
   'Para evitar que se venzan los elementos en el almacén y atender bien la orden de pedido, el auxiliar debe entregar',
  ('las unidades del lote de enero, que vence primero, y reordenar el estante para que lo más antiguo salga primero', 'Rotación: primero en entrar, primero en salir (y primero en vencer, primero en salir).'),
  [('las unidades del lote de abril, porque están adelante en el estante y así se atiende el pedido en menos tiempo', 'Deja envejecer el lote que vence antes.'),
   ('cinco unidades de cada lote, porque repartir la salida entre los dos lotes equilibra las existencias del almacén', 'Sigue dejando en riesgo el lote que vence primero.'),
   ('las unidades del lote de abril, porque los elementos más nuevos tienen mejor calidad y deben llegar primero a las ventanillas', 'La calidad no cambia el criterio de rotación.')],
  'Almacén: rotación de existencias (primero en entrar, primero en salir)', lib='', d=1, b=3, f='mejor', v=True,
  r='Rotación: sale primero lo que entró o vence primero.'),
]

EX = {
'M11q41': "**La regla.** En el método de costo promedio ponderado, cada vez que entra mercancía a un precio distinto se recalcula el costo unitario: valor total de las existencias dividido entre el número total de unidades. **Interpretación.** El promedio pondera por cantidad: pesan más las 30 resmas de $13.000 que las 20 de $12.000. **Paso a paso.** Valor inicial: 20 × 12.000 = 240.000. Entrada: 30 × 13.000 = 390.000. Total: 630.000 por 50 resmas. Costo unitario: 630.000 / 50 = 12.600. **En este caso.** Las salidas siguientes se valoran a $12.600. **Las trampas.** Promedio simple ($12.500); último precio ($13.000); primer precio ($12.000), que corresponde a otro método.",
'M11q42': "**La regla.** El consumo promedio mensual es la suma de los consumos de los meses observados dividida entre el número de meses; la cobertura de las existencias es el saldo dividido entre ese promedio. **Interpretación.** Usar un solo mes sobreestima o subestima la cobertura; el promedio suaviza las variaciones. **Paso a paso.** (18 + 22 + 26) / 3 = 66 / 3 = 22 unidades al mes. Cobertura: 66 / 22 = 3 meses. **En este caso.** Con ese dato el jefe puede programar el próximo pedido antes de llegar al mínimo. **Las trampas.** Tomar solo marzo (66 / 26 ≈ 2,54) o solo enero (66 / 18 ≈ 3,67); confundir el consumo total del trimestre con el mensual.",
'M11q43': "**La regla.** En el manejo de existencias se aplica la rotación: lo primero que entra (o lo primero que vence) es lo primero que sale. **Interpretación.** Si se entrega lo que está más a mano, el lote antiguo se queda atrás hasta vencerse, lo que genera pérdida de recursos y, en su momento, una baja. Reordenar el estante evita que el problema se repita. **En este caso.** El auxiliar entrega las diez unidades del lote de enero, registra la salida en el kardex con la orden firmada y deja el lote de enero adelante. **Las trampas.** Entregar lo que está adelante; repartir la salida; preferir lo nuevo por supuesta calidad.",
}
