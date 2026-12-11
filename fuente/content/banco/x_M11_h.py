# -*- coding: utf-8 -*-
"""Banco v1.7 · M11 Almacén e inventarios. Casos de dificultad 3 (q44-q52).
Cálculos de kardex (promedio ponderado y PEPS), punto de pedido, cobertura, reparto proporcional y conciliación
de la toma física. Todas las cifras se comprobaron con Python. Son prácticas de manejo de almacén, sin norma
específica: la referencia es el procedimiento de almacén de la entidad."""
from _h import MQ

QS = [
MQ('M11q44', "El kardex de tóner de la Procuraduría Regional de Santander se valora por costo promedio ponderado. En el mes: saldo inicial de 40 unidades a 12.000 pesos; compra de 60 a 13.500; salida de 50; compra de 30 a 14.000. Ahora debe registrar una nueva salida de 20 unidades y el compañero propone valorarla al último precio de compra.",
   "Si se aplica el método de costo promedio ponderado del kardex, la salida de las 20 unidades debe registrarse a",
  ("13.312,50 pesos por unidad, porque tras la última compra quedan 80 unidades con un valor total de 1.065.000 pesos en el kardex", "(645.000 + 420.000) ÷ 80 = 13.312,50."),
  [("14.000 pesos por unidad, porque es el último precio de compra y refleja mejor el costo actual del tóner en el mercado", "Ese es otro criterio; el kardex usa el promedio ponderado."),
   ("13.166,67 pesos por unidad, porque se promedian los tres precios de compra del mes: 12.000, 13.500 y 14.000 pesos", "El promedio simple ignora las cantidades de cada compra."),
   ("12.900 pesos por unidad, porque ese fue el costo promedio con el que se registró la primera salida de 50 unidades", "La compra posterior cambia el costo promedio.")],
  'Procedimiento de almacén: costo promedio ponderado', lib='', d=3, b=4, f='calculo',
  r='Promedio ponderado: se recalcula con cada entrada, pesando por cantidades.'),

MQ('M11q45', "El almacén de la Procuraduría Regional de Bolívar usa el método PEPS (primeras en entrar, primeras en salir) para valorar las resmas. Al iniciar el mes tenía 40 resmas a 12.000 pesos y luego compró 60 a 13.500. Se entregan 50 resmas a una dependencia y la auxiliar debe registrar el costo total de esa salida.",
   "Si se aplica el método PEPS al kardex de las resmas, el costo total de la salida de las 50 resmas es",
  ("615.000 pesos, porque salen primero las 40 resmas de 12.000 pesos y luego 10 de las compradas a 13.500 pesos", "40 × 12.000 + 10 × 13.500 = 615.000."),
  [("645.000 pesos, porque se valoran las 50 resmas al costo promedio ponderado de 12.900 pesos que resulta de las dos entradas", "Ese es el resultado con promedio, no con PEPS."),
   ("675.000 pesos, porque se valoran las 50 resmas al precio de la última compra, de 13.500 pesos", "Así se haría si salieran primero las últimas en entrar."),
   ("637.500 pesos, porque se valoran las 50 resmas al promedio simple de los dos precios del mes, 12.750 pesos por resma", "PEPS no promedia: consume los lotes en orden.")],
  'Procedimiento de almacén: método PEPS', lib='', d=3, b=4, f='calculo',
  r='PEPS: se agota primero el lote más antiguo, a su propio costo.'),

MQ('M11q46', "La División Administrativa fijó para el tóner esta regla: se hace el pedido cuando las existencias lleguen al consumo esperado durante el tiempo de entrega más un stock de seguridad. La sede consume en promedio 4 tóneres por día hábil, el proveedor tarda 6 días hábiles en entregar y el stock de seguridad es de 10. Hoy quedan 30 tóneres.",
   "Si se aplica la regla de punto de pedido que fijó la División Administrativa para el tóner, la auxiliar debe",
  ("hacer el pedido hoy, porque el punto de pedido es de 34 tóneres (4 × 6 + 10) y en el almacén ya quedan solo 30", "Punto de pedido: 24 + 10 = 34; hay 30."),
  [("esperar a que queden 24 tóneres, porque ese es el consumo durante los 6 días hábiles que tarda en entregar el proveedor", "Falta sumar el stock de seguridad."),
   ("esperar a que queden 10 tóneres, porque el stock de seguridad es el nivel en el que se hace el pedido", "En 10 se agotaría antes de que llegue el pedido."),
   ("esperar a que se acaben los tóneres, porque así se evita tener existencias inmovilizadas en el almacén de la sede", "Así la sede se quedaría sin tóner varios días.")],
  'Procedimiento de almacén: punto de pedido', lib='', d=3, b=4, f='calculo',
  r='Punto de pedido = consumo durante la entrega + stock de seguridad.'),

MQ('M11q47', "En la toma física de fin de año, el kardex de cajas de archivo de la Procuraduría Provincial de Tunja dice 120 y en la bodega hay 112. Al revisar los soportes, el auxiliar encuentra una solicitud firmada y recibida por la Secretaría por 8 cajas, que se entregaron el 28 de diciembre pero nunca se registraron en el kardex.",
   "De acuerdo con las buenas prácticas de manejo de inventarios y de la toma física de fin de año, el auxiliar debe",
  ("registrar la salida de las 8 cajas con su soporte y dejar constancia en el acta de que la diferencia quedó explicada", "La diferencia tiene soporte: es una salida sin registrar."),
  [("registrar un faltante de 8 cajas en el acta de la toma física y reportarlo para que se investigue la pérdida de los elementos", "No hay faltante: las cajas salieron con soporte."),
   ("ajustar el conteo físico a 120 cajas para que coincida con el kardex, porque el kardex es el registro oficial del almacén", "El conteo físico no se cambia para cuadrar."),
   ("dejar el kardex en 120 cajas hasta el año siguiente, porque la toma física ya se cerró y no se pueden registrar más movimientos", "La salida debe registrarse con su fecha y soporte.")],
  'Procedimiento de almacén: toma física y conciliación', lib='', d=3, b=4, f='mejor',
  r='Antes de declarar un faltante, se buscan movimientos con soporte sin registrar.'),

MQ('M11q48', "La orden de compra dice 50 sillas a 380.000 pesos cada una. Llegan 50 sillas con una factura a 410.000 pesos por unidad; al revisarlas, 2 vienen con el espaldar partido. El proveedor pide que el almacén firme la entrada por las 50 sillas al precio de la factura, «para no demorar el pago».",
   "De acuerdo con las buenas prácticas de recepción de bienes en el almacén de la entidad, el auxiliar debe",
  ("registrar solo las 48 sillas en buen estado, al precio de la orden de compra, e informar al supervisor del contrato", "Se registra lo recibido conforme, al precio pactado."),
  [("firmar la entrada por las 50 sillas al precio de la factura, porque el supervisor resolverá después", "La entrada certifica lo que se recibió en buen estado."),
   ("registrar las 50 sillas al precio de la orden y dejar las 2 dañadas en el almacén, porque el proveedor las repondrá después", "Las dañadas no se reciben como buenas."),
   ("devolver todo el pedido al proveedor, porque basta que una parte venga dañada o con otro precio para rechazar la entrega", "Se reciben las conformes y se reportan las novedades.")],
  'Procedimiento de almacén: recepción de bienes', lib='', d=3, b=4, f='mejor',
  r='La entrada de almacén registra lo recibido conforme, al precio de la orden.'),

MQ('M11q49', "La Procuraduría Regional del Huila tiene 180 resmas en su almacén y consume en promedio 45 al mes. La política interna dice que las existencias no deben superar dos meses de consumo. Un compañero quiere hacer el pedido mensual de 45 resmas, como todos los meses, porque «así está programado».",
   "Si se aplica la política de existencias máximas de papel de la regional, la auxiliar debe proponer que",
  ("no se pida papel este mes, porque las 180 resmas cubren 4 meses de consumo, el doble de la cobertura máxima", "180 ÷ 45 = 4 meses; el máximo es 2."),
  [("se haga el pedido de 45 resmas, porque la programación mensual debe cumplirse aunque haya existencias suficientes", "Pedir aumentaría un exceso que ya existe."),
   ("se pidan 90 resmas, porque la política permite tener hasta dos meses de consumo en el almacén de la regional", "Los dos meses son el máximo de existencias, no el pedido."),
   ("se devuelvan 90 resmas al proveedor, porque las existencias deben quedar exactamente en dos meses de consumo", "La política es un tope; basta con no pedir.")],
  'Procedimiento de almacén: niveles de existencias', lib='', d=3, b=3, f='calculo',
  r='Cobertura = existencias ÷ consumo mensual; si supera el máximo, no se pide.'),

MQ('M11q50', "El kardex de carpetas de la Procuraduría Provincial de Neiva muestra 150 unidades, pero el conteo da 120. El auxiliar revisa y encuentra que una entrada de 30 carpetas del 5 de octubre quedó registrada dos veces con el mismo número de factura. Su compañero propone borrar la línea repetida del kardex para que no quede rastro del error.",
   "De acuerdo con las buenas prácticas de registro y corrección del kardex de la sede, el auxiliar debe",
  ("registrar un ajuste que anule la entrada duplicada, con la explicación y el soporte, sin borrar la línea original", "El error se corrige con un registro visible y soportado."),
  [("borrar la línea repetida, como propone el compañero, porque el kardex debe mostrar solo los movimientos reales", "Borrar deja sin rastro la corrección."),
   ("reportar un faltante de 30 carpetas, porque el conteo físico es menor que el saldo que muestra el kardex de la sede", "No hay faltante: la diferencia es el registro doble."),
   ("registrar una salida de 30 carpetas con fecha de hoy, sin explicación, para que el saldo coincida con el conteo físico", "Una salida inexistente oculta la causa real.")],
  'Procedimiento de almacén: corrección de registros', lib='', d=3, b=4, f='mejor',
  r='En el kardex no se borra: se corrige con un ajuste explicado y soportado.'),

MQ('M11q51', "El almacén tiene solo 60 resmas y tres dependencias piden en el mismo día: la División Administrativa 40, la Financiera 30 y Gestión Humana 20. El jefe ordena repartir en proporción a lo pedido, redondeando al entero, sin que el total pase de 60. Un compañero sugiere dar 20 a cada una, «para ser justos».",
   "Si se aplica la regla de reparto proporcional que fijó el jefe, las 60 resmas disponibles se distribuyen así:",
  ("27 a la División Administrativa, 20 a la Financiera y 13 a Gestión Humana, que son dos tercios de lo pedido", "60 ÷ 90 = 2/3: 26,7 → 27; 20; 13,3 → 13."),
  [("20 a cada dependencia, como propone el compañero, porque el reparto en partes iguales es el más justo para las tres", "El jefe ordenó repartir en proporción a lo pedido."),
   ("40 a la División Administrativa y 20 a la Financiera, porque se atienden completos primero los pedidos más grandes", "Así Gestión Humana queda sin nada y no hay proporción."),
   ("26 a la División Administrativa, 20 a la Financiera y 13 a Gestión Humana, porque los decimales se eliminan siempre", "Truncar deja una resma sin repartir: suman 59.")],
  'Procedimiento de almacén: atención de pedidos', lib='', d=3, b=4, f='calculo',
  r='Reparto proporcional: cada una recibe la misma fracción de lo que pidió.'),

MQ('M11q52', "Para el pedido bimestral, la regla de la sede es: cantidad = consumo de dos meses + nivel mínimo − existencias. El consumo es de 30 resmas al mes, el nivel mínimo es de 20 y hay 35 en el almacén. El proveedor solo vende cajas cerradas de 10 resmas y el contrato no permite pedir menos de lo que la regla indica.",
   "Si se aplica la regla del pedido bimestral de la sede y la condición del proveedor, la orden de pedido debe ser de",
  ("5 cajas, porque la regla da 45 resmas (60 + 20 − 35) y, con cajas de 10, hay que redondear hacia arriba", "45 resmas → 4,5 cajas → 5 cajas."),
  [("4 cajas, porque la regla da 45 resmas y al redondear 4,5 cajas hacia abajo se evita el exceso", "Con 40 resmas no se cubre lo que pide la regla."),
   ("8 cajas, porque se suman el consumo de dos meses y el nivel mínimo, 80 resmas, y se redondea al número de cajas", "Faltó restar las 35 resmas que hay en el almacén."),
   ("2 cajas, porque se toma el consumo de un mes más el nivel mínimo, menos las existencias: 15 resmas, redondeadas", "La regla del pedido bimestral usa dos meses de consumo.")],
  'Procedimiento de almacén: orden de pedido', lib='', d=3, b=3, f='calculo',
  r='Si se compra por cajas, la cantidad de la regla se redondea hacia arriba.'),
]

EX = {
'M11q44': "**La regla.** En el costo promedio ponderado, cada entrada recalcula el costo unitario: valor total del saldo ÷ unidades del saldo; las salidas se valoran al promedio vigente. **Paso a paso.** Saldo inicial: 40 × 12.000 = 480.000. Compra: 60 × 13.500 = 810.000; saldo 100 unidades por 1.290.000; promedio 12.900. Salida de 50: 645.000; quedan 50 por 645.000. Compra: 30 × 14.000 = 420.000; saldo 80 por 1.065.000; promedio 13.312,50. Salida de 20: 266.250. **Interpretación.** El promedio pesa cada precio por su cantidad. **En este caso.** La salida va a 13.312,50. **Las trampas.** Último precio; promedio simple de precios; promedio desactualizado.",
'M11q45': "**La regla.** En el método PEPS (primeras en entrar, primeras en salir), las salidas consumen primero las unidades del lote más antiguo, a su costo, y luego las del siguiente. **Paso a paso.** Lote 1: 40 resmas a 12.000 = 480.000. Faltan 10, que salen del lote 2: 10 × 13.500 = 135.000. Total: 615.000. Quedan 50 resmas a 13.500. **Interpretación.** PEPS no promedia: cada unidad conserva el costo de su lote. **En este caso.** El costo de la salida es 615.000 pesos. **Las trampas.** Aplicar el promedio ponderado (645.000); valorar al último precio (675.000); promediar los dos precios (637.500).",
'M11q46': "**La regla.** El punto de pedido es el nivel de existencias en el que debe hacerse el pedido para que lo nuevo llegue antes de agotar lo que hay: consumo durante el tiempo de entrega + stock de seguridad. **Paso a paso.** Consumo en la entrega: 4 × 6 = 24. Más seguridad: 24 + 10 = 34. Existencias hoy: 30, por debajo de 34. **Interpretación.** El pedido ya va tarde: la sede empezará a usar parte del stock de seguridad. **En este caso.** Se pide hoy. **Las trampas.** Olvidar el stock de seguridad (24); pedir en el stock de seguridad (10); esperar a agotar.",
'M11q47': "**La regla.** En la toma física, una diferencia entre el kardex y el conteo se analiza antes de declararla: se revisan entradas y salidas con soporte que no se registraron, errores de digitación y movimientos en tránsito. Solo lo que no se explica se reporta como faltante o sobrante. **Interpretación.** El conteo físico no se ajusta para cuadrar; se corrige el registro que estaba incompleto. **En este caso.** La solicitud firmada y recibida es el soporte de la salida de 8 cajas: 120 − 8 = 112, igual al conteo. Se registra con su soporte y se deja constancia en el acta. **Las trampas.** Declarar un faltante; cambiar el conteo; aplazar el registro.",
'M11q48': "**La regla.** En la recepción, el almacén verifica la cantidad, el estado y las condiciones pactadas en la orden de compra o el contrato, y la entrada de almacén certifica lo efectivamente recibido a satisfacción. Las diferencias de cantidad, calidad o precio se informan al supervisor del contrato. **Interpretación.** Firmar por lo que no se recibió bien, o a un precio distinto del pactado, compromete pagos indebidos. **En este caso.** Se reciben 48 sillas al precio de la orden, y se informan las 2 dañadas y la diferencia de precio. **Las trampas.** Firmar por todo; recibir como buenas las dañadas; rechazar el pedido completo.",
'M11q49': "**La regla.** La cobertura de existencias se mide en meses de consumo: existencias ÷ consumo mensual. Si una política fija un máximo, no se hacen pedidos que la sobrepasen. **Paso a paso.** 180 ÷ 45 = 4 meses. Máximo permitido: 2 meses (90 resmas). Exceso: 90 resmas. **Interpretación.** La programación de pedidos se ajusta a las existencias reales. **En este caso.** No se pide este mes; el pedido se retoma cuando las existencias bajen al nivel que fija la política. **Las trampas.** Pedir por costumbre; confundir el máximo con el pedido; devolver lo que ya se compró.",
'M11q50': "**La regla.** Los registros del kardex son soportes de la gestión de bienes: un error no se borra, se corrige con un registro de ajuste que diga qué se corrige, por qué y con qué soporte, de modo que quede la trazabilidad. **Interpretación.** La diferencia de 30 carpetas no es un faltante: es la entrada registrada dos veces con la misma factura. **En este caso.** Se registra un ajuste que anula la entrada duplicada, citando la factura; el saldo queda en 120, igual al conteo. **Las trampas.** Borrar la línea; declarar un faltante; inventar una salida.",
'M11q51': "**La regla.** En un reparto proporcional, cada solicitante recibe la misma fracción de lo que pidió: disponible ÷ total pedido. **Paso a paso.** Pedido total: 40 + 30 + 20 = 90. Fracción: 60 ÷ 90 = 2/3. División Administrativa: 40 × 2/3 = 26,67 → 27. Financiera: 30 × 2/3 = 20. Gestión Humana: 20 × 2/3 = 13,33 → 13. Total: 60. **Interpretación.** Al redondear al entero más cercano, la suma se mantiene en 60. **En este caso.** 27, 20 y 13. **Las trampas.** Repartir en partes iguales; atender primero a los grandes; truncar decimales y dejar una resma sin repartir.",
'M11q52': "**La regla.** La cantidad a pedir se calcula con la regla de la sede y, si el proveedor vende por empaques cerrados, se redondea hacia arriba al número de empaques que la cubre, porque el contrato no permite pedir menos. **Paso a paso.** Consumo de dos meses: 30 × 2 = 60. Más mínimo: 60 + 20 = 80. Menos existencias: 80 − 35 = 45. Cajas de 10: 45 ÷ 10 = 4,5 → 5 cajas (50 resmas). **Interpretación.** Las 5 resmas extra son el costo de comprar por cajas. **En este caso.** Se piden 5 cajas. **Las trampas.** Redondear hacia abajo (4); no restar existencias (8); usar un solo mes (2).",
}
