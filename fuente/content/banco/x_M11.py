# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M11 Manejo de inventarios y almacén (q11-q28)."""
from _h import MQ

QS = [
MQ('M11q11', 'El almacén de la Secretaría General entrega a la Procuraduría Regional de Sucre una caja con 10 tóneres para las impresoras. El auxiliar debe registrarlos en el control de la dependencia.', 'Los tóneres se controlan como',
  ('bienes de consumo, por cantidades', 'Correcto. Se gastan con el uso.'),
  [('bienes devolutivos, con una placa para cada tóner y un responsable asignado', 'No son devolutivos.'),
   ('activos fijos de la regional, que deben inscribirse en el inventario individual del jefe', 'Son de consumo.'),
   ('bienes devolutivos, porque se instalan en equipos que tienen placa', 'El tóner se gasta.')],
  'Procedimiento de almacén', lib='', d=1, b=2, f='comprension', r='Consumo: se gasta; se controla por cantidades.'),
MQ('M11q12', 'Llega a la Procuraduría Provincial de Ibagué una silla ergonómica nueva para el auxiliar. El almacén se la entrega con placa.', 'Por ser un bien devolutivo, la silla',
  ('debe quedar registrada en el inventario individual de su responsable', 'Correcto.'),
  [('se registra en el kardex por cantidades, junto con el papel y los demás elementos de consumo', 'El kardex controla consumo.'),
   ('no necesita registro, porque es un elemento de uso personal del servidor', 'Todo devolutivo se registra.'),
   ('se registra solo en el inventario general de la entidad, sin un responsable', 'Debe tener responsable.')],
  'Procedimiento de almacén', lib='', d=1, b=2, f='comprension', r='Devolutivo: placa y responsable.'),
MQ('M11q13', 'El proveedor entrega en el almacén de la División Administrativa 50 resmas de papel. La factura dice 50 resmas y el contrato también. El auxiliar las cuenta y están completas y en buen estado.', 'El siguiente paso es',
  ('firmar el acta de recibo y elaborar el comprobante de entrada al almacén', 'Correcto.'),
  [('entregarlas de inmediato a las dependencias que las pidieron, sin registrar su ingreso al almacén', 'Primero ingresan.'),
   ('elaborar el comprobante de salida, porque las resmas saldrán pronto hacia las dependencias', 'La salida es después.'),
   ('enviar la factura a la Oficina de Control Interno para que verifique las cantidades', 'La OCI no recibe bienes.')],
  'Procedimiento de almacén', lib='', d=1, b=2, f='quesigue', r='Ingreso: verificar, acta de recibo, comprobante de entrada.'),
MQ('M11q14', 'El almacén entrega a la Procuraduría Regional de Boyacá 20 carpetas y 10 resmas solicitadas en una orden de pedido. El auxiliar las recibe.', 'Para que quede soporte de la entrega, se requiere',
  ('el comprobante de salida con la firma de quien recibe', 'Correcto.'),
  [('un acta de reunión entre el almacenista y el auxiliar en la que se describan los elementos', 'No es el soporte.'),
   ('un oficio de la regional al almacén agradeciendo la entrega de los elementos', 'No es soporte de salida.'),
   ('el comprobante de entrada, porque los elementos entran a la regional', 'La entrada es al almacén.')],
  'Procedimiento de almacén', lib='', d=1, b=2, f='quesigue', r='Salida: comprobante con firma de recibido.'),
MQ('M11q15', 'Al nuevo auxiliar de la Delegada de Instrucción le asignan un computador portátil, una silla y un escritorio que antes estaban en el almacén.', 'Para que quede claro quién responde por esos bienes, debe',
  ('actualizarse su inventario individual con las placas de los tres bienes', 'Correcto.'),
  [('anotarlos en una libreta de la dependencia que lleva el jefe inmediato', 'El soporte es el inventario individual.'),
   ('dejarlos registrados a nombre del almacenista, que fue quien los entregó', 'El responsable es quien los usa.'),
   ('esperar a la toma física de fin de año para registrar la asignación', 'Se registra al asignar.')],
  'Procedimiento de almacén; Ley 1952 de 2019, art. 38, num. 22', lib='L1952', d=1, b=2, f='quesigue', r='Asignación: inventario individual del responsable.'),
MQ('M11q16', 'En la Procuraduría Provincial de Tunja hay tres escritorios en buen estado que ya nadie usa, porque se redujo el personal. Están ocupando espacio en una oficina.', 'Lo correcto es',
  ('reintegrarlos al almacén con el comprobante de reintegro', 'Correcto.'),
  [('regalarlos a una escuela del municipio, porque así siguen prestando un servicio a la comunidad', 'No se puede disponer de bienes públicos así.'),
   ('dejarlos en la oficina hasta que alguien los vuelva a necesitar algún día', 'Mejor reintegrarlos.'),
   ('pedir su baja por obsolescencia, aunque estén en buen estado', 'La baja es para inservibles u obsoletos.')],
  'Procedimiento de almacén', lib='', d=1, b=3, f='quesigue', r='Lo que no se usa vuelve al almacén: reintegro.'),
MQ('M11q17', 'Un técnico certificó que cinco computadores de la Procuraduría Regional del Cauca ya no tienen reparación. El jefe propone sacarlos al reciclaje esta misma semana para liberar espacio.', 'Antes de que los bienes salgan del inventario, se requiere',
  ('el concepto técnico y el acto administrativo de baja', 'Correcto.'),
  [('solo el concepto técnico, porque demuestra que los computadores ya no sirven y eso basta', 'Falta el acto administrativo.'),
   ('la autorización verbal del jefe de la regional, porque es quien tiene los bienes a cargo', 'Se requiere acto de baja.'),
   ('una foto de los computadores dañados, que se archiva en la carpeta de inventarios', 'No es el soporte.')],
  'Procedimiento de almacén (baja de bienes)', lib='', d=2, b=3, f='quesigue', r='Baja: concepto técnico + acto administrativo.'),
MQ('M11q18', 'Una compañera nueva del almacén pregunta para qué sirve el kardex del papel.', 'El kardex sirve para',
  ('registrar las entradas, las salidas y el saldo de cada elemento', 'Correcto.'),
  [('registrar el nombre de cada servidor que tiene a cargo un bien devolutivo con placa', 'Eso es el inventario individual.'),
   ('llevar la contabilidad de todos los gastos de la entidad', 'Es un control de existencias.'),
   ('registrar las bajas de bienes ordenadas por la entidad', 'No es su función principal.')],
  'Procedimiento de almacén', lib='', d=1, b=1, f='comprension', r='Kardex: entradas, salidas y saldo.'),
MQ('M11q19', 'El kardex de resmas de la Procuraduría Provincial de Cali muestra un saldo inicial de 40 resmas. En el mes entraron 25 y salieron 30. El auxiliar debe calcular el saldo final para compararlo con lo que hay en la bodega.', 'El saldo final es de',
  ('35 resmas', 'Correcto. 40 + 25 − 30 = 35.'),
  [('45 resmas, porque las salidas se restan del saldo inicial y luego se suman dos veces las entradas', 'Cálculo errado.'),
   ('15 resmas, porque solo se restan las salidas de las entradas del mes', 'Olvida el saldo inicial.'),
   ('95 resmas, porque se suman todos los movimientos del mes', 'Las salidas se restan.')],
  'Kardex: saldo = saldo inicial + entradas − salidas', lib='', d=1, b=3, f='calculo', r='Saldo = inicial + entradas − salidas.'),
MQ('M11q20', 'En la toma física de la Procuraduría Regional de Atlántico, el auxiliar encuentra un archivador cuya placa está desprendida y rota; no se puede leer el número.', 'Lo correcto es',
  ('reportarlo para que se vuelva a plaquetear', 'Correcto.'),
  [('escribir a mano un número de placa cualquiera sobre el archivador, para no dejarlo sin identificación', 'No se inventan placas.'),
   ('retirarlo del inventario, porque sin placa no se puede identificar', 'Sigue siendo un bien de la entidad.'),
   ('dejarlo así y no reportarlo, porque el bien sigue estando en la oficina', 'Debe reportarse.')],
  'Procedimiento de almacén (toma física)', lib='', d=1, b=2, f='quesigue', r='Placa ilegible: reportar para plaquetear.'),
MQ('M11q21', 'Un servidor de la Procuraduría Provincial de Armenia se acerca al almacén y pide de forma verbal dos resmas y una caja de ganchos «para su oficina». No trae orden de pedido.', 'El almacenista debe',
  ('pedirle la orden de pedido firmada por quien autoriza', 'Correcto.'),
  [('entregarle los elementos y pedirle que después envíe la orden firmada por su jefe inmediato', 'Sin soporte previo no se entrega.'),
   ('entregarle los elementos si son de poco valor, porque no requieren orden de pedido', 'Todo pedido necesita soporte.'),
   ('negarle los elementos y reportarlo a control interno', 'No hay razón para reportarlo.')],
  'Procedimiento de almacén', lib='', d=1, b=3, f='quesigue', r='Sin orden de pedido firmada, no hay salida.'),
MQ('M11q22', 'En la toma física de la Procuraduría Regional de Córdoba falta un ventilador de bajo valor. El auxiliar, para evitar problemas, compra uno igual con su dinero y lo pone en la oficina sin decir nada.', 'Esta actuación es',
  ('inadecuada, porque el faltante debe informarse por escrito al jefe y al almacén', 'Correcto. Contraste con M11q01.'),
  [('adecuada, porque el auxiliar repuso el bien y la entidad no sufrió ningún daño patrimonial', 'Oculta el faltante.'),
   ('adecuada, siempre que el ventilador nuevo sea de la misma marca y modelo que el anterior', 'Sigue ocultando.'),
   ('inadecuada solo porque debió comprar un ventilador de mejor calidad', 'La falla es no informar.')],
  'Procedimiento de almacén; Ley 1952 de 2019, art. 38, num. 23', lib='L1952', d=2, b=3, f='contrastado', r='Faltante: informar por escrito; no reponer a escondidas.'),
MQ('M11q23', 'La Procuraduría Provincial de Juzgamiento de Cúcuta usa en promedio 10 resmas al mes. Un compañero propone pedir 60 resmas de una vez «para no volver a pedir en el año».', 'Desde la gestión de recursos, lo adecuado es',
  ('pedir según el consumo real y programar los pedidos', 'Correcto. Competencia de gestión de recursos.'),
  [('pedir las 60 resmas, porque tener reserva evita que la dependencia se quede sin papel en el año', 'Acapara recursos.'),
   ('pedir 120 resmas, para tener reserva por dos años', 'Más acaparamiento.'),
   ('no pedir papel y usar el de otra dependencia cuando se acabe', 'No es gestión.')],
  'Competencia comportamental: gestión de recursos', lib='DICC', d=1, b=3, f='mejor', r='Pedir lo que se necesita, cuando se necesita.'),
MQ('M11q24', 'Para la toma física de fin de año, un compañero propone ahorrar tiempo: imprimir el inventario y firmarlo como «verificado», sin revisar los bienes, porque «todo está igual que el año pasado».', 'La forma correcta de hacer la toma física es',
  ('contar y revisar uno a uno los bienes y compararlos con el inventario', 'Correcto. Función 8 de la OPEC.'),
  [('firmar el inventario como verificado, porque los bienes no se han movido desde el año pasado', 'Sería certificar algo no verificado.'),
   ('revisar solo los bienes de mayor valor, porque los de menor valor no afectan el inventario', 'Todos se verifican.'),
   ('pedirle a cada servidor que certifique por correo que tiene sus bienes', 'No es verificación física.')],
  'OPEC, función 8', lib='', d=1, b=3, f='quesigue', r='Toma física: contar y comparar uno a uno.'),
MQ('M11q25', 'La Oficina de Prensa le presta a la División Financiera un videoproyector «por unas semanas». Pasan cuatro meses y el videoproyector sigue en Financiera, pero figura en el inventario de un servidor de Prensa.', 'Lo correcto es',
  ('hacer el traslado formal para que el inventario refleje dónde está el bien y quién responde', 'Correcto.'),
  [('dejarlo así, porque el bien sigue dentro de la misma Secretaría General', 'El inventario debe reflejar la realidad.'),
   ('pedirle a Financiera que lo devuelva a Prensa sin importar si lo necesita', 'Depende de la necesidad; lo clave es formalizar.'),
   ('reportarlo como faltante en el inventario de Prensa', 'No falta: está en otro sitio.')],
  'Procedimiento de almacén (traslados)', lib='', d=1, b=3, f='quesigue', r='Bien en otro sitio: traslado formal.'),
MQ('M11q26', 'Al cierre del mes, el kardex del almacén dice que hay 120 cajas de archivo, pero contabilidad registra 132.', 'Ante esta diferencia, lo adecuado es',
  ('revisar los comprobantes de entrada y salida para encontrar el origen y conciliar', 'Correcto.'),
  [('ajustar el kardex a 132 cajas, porque la contabilidad siempre tiene la cifra correcta', 'No se ajusta sin soporte.'),
   ('ajustar la contabilidad a 120 cajas, porque el kardex es el registro más reciente', 'Tampoco.'),
   ('dejar la diferencia, porque los registros nunca coinciden exactamente', 'Deben coincidir.')],
  'Procedimiento de almacén (conciliación)', lib='', d=2, b=3, f='quesigue', r='Kardex, físico y contabilidad deben coincidir.'),
MQ('M11q27', 'Al llegar un lunes a la Procuraduría Provincial de Ibagué, el auxiliar encuentra la puerta forzada y faltan dos computadores portátiles.', 'Lo que debe hacer es',
  ('informar de inmediato al jefe y al almacén y denunciar ante la autoridad competente', 'Correcto.'),
  [('esperar unos días por si los computadores aparecen en otra oficina de la sede', 'La puerta forzada indica hurto.'),
   ('descargar los bienes del inventario sin informar, porque fueron hurtados', 'Debe informarse y soportarse.'),
   ('comprar computadores de reemplazo con dinero de la caja menor', 'No es el procedimiento.')],
  'Ley 1952 de 2019, art. 38, nums. 22 y 23', lib='L1952', d=1, b=3, f='quesigue', r='Hurto: informar y denunciar.'),
MQ('M11q28', 'Un auxiliar nuevo de la División Administrativa quiere ponerle placa de inventario a cada resma de papel que entra al almacén, «para tener más control».', 'Usted le explica que',
  ('los bienes de consumo se controlan por cantidades en el kardex, sin placa', 'Correcto.'),
  [('tiene razón, porque todo bien que entra al almacén debe tener placa y un responsable asignado', 'Solo los devolutivos.'),
   ('tiene razón, pero solo para las resmas de papel de mayor gramaje', 'No aplica a consumo.'),
   ('las resmas no se registran de ninguna forma, porque se gastan rápido', 'Se registran en el kardex.')],
  'Procedimiento de almacén', lib='', d=1, b=2, f='contrastado', r='Consumo: kardex. Devolutivo: placa.'),
]

EX = {
'M11q11': '''**La regla.** Los bienes de **consumo** se gastan con el uso (papel, tóner, carpetas) y se controlan por **cantidades** en el kardex. Los **devolutivos** duran, se devuelven y tienen **placa** y **responsable** (procedimiento general de almacén de las entidades públicas).

**Interpretación.** La pregunta clave es: ¿el bien se acaba al usarlo? El tóner se agota, aunque se instale en una impresora que sí es devolutiva.

**En este caso.** Se registran 10 tóneres como consumo.

**Las trampas.** Ponerle placa a cada tóner, llevarlos al inventario individual o confundirlos con la impresora.''',
'M11q12': '''**La regla.** Los bienes **devolutivos** (computadores, sillas, impresoras) tienen **placa** y quedan a cargo de un **responsable**, registrados en su **inventario individual**.

**Interpretación.** El inventario individual permite saber quién responde por cada bien (Ley 1952, art. 38, nums. 22 y 23).

**En este caso.** La silla se agrega al inventario individual del auxiliar con su placa.

**Las trampas.** El kardex es para consumo. «Uso personal» no exime de registro. Un bien sin responsable no tiene control.''',
'M11q13': '''**La regla.** El **ingreso al almacén**: el bien se recibe, se **verifica contra la factura y el contrato** y se soporta con el **acta de recibo** y el **comprobante de entrada**.

**Interpretación.** Sin comprobante de entrada, el bien no existe en los registros: luego no se puede entregar ni controlar.

**En este caso.** Las cantidades coinciden: se firma el acta y se hace el comprobante de entrada.

**Las trampas.** Entregar sin registrar el ingreso; hacer la salida antes de la entrada; mandar la factura a la OCI, que no recibe bienes.''',
'M11q14': '''**La regla.** La **salida** del almacén se hace según las existencias y el pedido, con un **comprobante de salida** que firma **quien recibe**.

**Interpretación.** La firma de recibido es la prueba de que los elementos llegaron a la dependencia; sin ella, el almacén no puede justificar el movimiento en el kardex.

**En este caso.** El auxiliar firma el comprobante de salida.

**Las trampas.** Un acta de reunión o un oficio de agradecimiento no son soportes de salida. El comprobante de entrada es del ingreso al almacén.''',
'M11q15': '''**La regla.** La **asignación** de un bien devolutivo a un servidor se registra en su **inventario individual**. El servidor debe vigilar y salvaguardar los bienes encomendados (Ley 1952, art. 38, num. 22).

**Interpretación.** El inventario individual es el soporte que permite exigir cuentas: si un bien falta, se sabe quién lo tenía.

**En este caso.** Se actualiza el inventario del nuevo auxiliar con las tres placas.

**Las trampas.** Una libreta informal no es soporte. El almacenista no responde por lo asignado a otros. No se espera a la toma física.''',
'M11q16': '''**La regla.** El bien que ya no se usa **vuelve al almacén** mediante **comprobante de reintegro**, y sale del inventario individual del responsable. La **baja** es solo para bienes inservibles u obsoletos.

**Interpretación.** Reintegrar permite asignar esos escritorios a otra dependencia que los necesite y libera al servidor de la responsabilidad.

**En este caso.** Los tres escritorios se reintegran.

**Las trampas.** Regalar bienes públicos requiere un procedimiento legal; dejarlos ocupa espacio; darlos de baja en buen estado no procede.''',
'M11q17': '''**La regla.** La **baja** retira del inventario los bienes inservibles u obsoletos con **concepto técnico** y **acto administrativo** de baja, que define también su destino (enajenación, donación, reciclaje, destrucción).

**Interpretación.** Sin acto de baja, los bienes siguen en los registros y alguien responde por ellos.

**En este caso.** Con el concepto técnico, se tramita el acto de baja antes de sacarlos.

**Las trampas.** El concepto técnico solo no basta. La autorización verbal del jefe no es acto administrativo. Una foto no es soporte.''',
'M11q18': '''**La regla.** El **kardex** es el registro de **entradas, salidas y saldo** de cada elemento (en especial los de consumo). El saldo del kardex debe coincidir con lo físico y con contabilidad.

**Interpretación.** El kardex permite saber cuánto hay sin contar todo cada día y detectar diferencias en las tomas físicas.

**En este caso.** Sirve para controlar las existencias del papel.

**Las trampas.** Los responsables de devolutivos van en el inventario individual. No es toda la contabilidad. Las bajas tienen su propio trámite.''',
'M11q19': '''**La regla.** En el kardex, **saldo final = saldo inicial + entradas − salidas**.

**Paso a paso.**
1. Saldo inicial: 40.
2. Más entradas: 40 + 25 = 65.
3. Menos salidas: 65 − 30 = **35**.

**En Excel:** si B2 es el saldo inicial, C2 las entradas y D2 las salidas: `=B2+C2-D2`. Para un kardex de movimientos: en la fila de cada movimiento, `=E1+C2-D2` (saldo anterior + entrada − salida) y se copia hacia abajo.

**Interpretación.** Si en la bodega hay menos de 35, hay un faltante que debe reportarse.

**Las trampas.** Olvidar el saldo inicial (15) o sumar las salidas (95).''',
'M11q20': '''**La regla.** En la toma física, si una **placa está ilegible o caída**, se **reporta** para que el almacén vuelva a plaquetear el bien.

**Interpretación.** La placa es la identidad del bien en los registros. Inventar un número rompe la correspondencia con el inventario.

**En este caso.** El auxiliar identifica el archivador por su descripción y ubicación y lo reporta.

**Las trampas.** Escribir un número cualquiera, retirar el bien del inventario o no reportarlo.''',
'M11q21': '''**La regla.** El **pedido** de una dependencia se hace con **orden de pedido firmada por quien autoriza**. El almacén entrega con base en ese soporte y en las existencias.

**Interpretación.** El control no depende del valor: sin soporte, el almacén no puede justificar la salida en el kardex.

**En este caso.** El almacenista le explica que necesita la orden firmada.

**Las trampas.** Entregar y pedir el soporte después, eximir los elementos de poco valor o reportar al servidor sin motivo.''',
'M11q22': '''**La regla.** Ante un **faltante**, se informa **por escrito** al jefe y al almacén de inmediato; **no se repone por cuenta propia** ni se «ajusta» el registro. El servidor debe rendir cuenta oportuna de los bienes (Ley 1952, art. 38, num. 23).

**Interpretación.** Es el caso contrastado de M11q01. Reponer a escondidas oculta lo que pasó (¿hurto?, ¿traslado?, ¿pérdida?) e impide que la entidad tome medidas.

**En este caso.** La actuación es inadecuada aunque la intención sea buena.

**Las trampas.** «No hubo daño» desconoce el deber de informar; la marca del ventilador no importa.''',
'M11q23': '''**La regla.** La competencia de **gestión de recursos** pide programar y racionalizar los recursos asignados: **pedir lo que se necesita, cuando se necesita** (Diccionario de competencias).

**Interpretación.** Acaparar seis meses de papel inmoviliza recursos que otras dependencias pueden necesitar, ocupa espacio y aumenta el riesgo de deterioro o pérdida.

**En este caso.** Se programan pedidos según el consumo (por ejemplo, 10 a 15 resmas por mes).

**Las trampas.** «Tener reserva» parece prudente, pero es acaparamiento. No pedir y usar lo ajeno no es gestión.''',
'M11q24': '''**La regla.** La **toma física** consiste en **contar y revisar uno a uno** los bienes y compararlos con el inventario registrado (función 8 de la OPEC).

**Interpretación.** Firmar como verificado lo que no se revisó es certificar algo falso. Aunque «todo esté igual», puede haber traslados, daños o faltantes.

**En este caso.** Se revisa cada bien, con su placa y ubicación.

**Las trampas.** Firmar sin revisar; revisar solo lo de mayor valor; reemplazar la verificación física por certificaciones por correo.''',
'M11q25': '''**La regla.** Cuando un bien pasa de un servidor o dependencia a otra, se hace el **traslado formal** y se actualizan **ambos inventarios**.

**Interpretación.** Un préstamo informal que se prolonga hace que el inventario mienta: quien responde (el servidor de Prensa) no tiene el bien.

**En este caso.** Si Financiera lo sigue necesitando, se formaliza el traslado.

**Las trampas.** «Sigue en la misma Secretaría» no basta. Obligar a devolverlo sin analizar la necesidad. Reportarlo como faltante cuando se sabe dónde está.''',
'M11q26': '''**La regla.** El saldo del **kardex**, la existencia **física** y el registro **contable** deben **coincidir**. Si no coinciden, se **concilian**: se revisan los comprobantes de entrada y salida para encontrar el origen de la diferencia.

**Interpretación.** Una diferencia de 12 cajas puede ser un comprobante sin registrar, un error de digitación o un faltante real. Solo se sabe revisando los soportes.

**En este caso.** Se revisan los comprobantes del período y se corrige el registro que esté mal, con soporte.

**Las trampas.** Ajustar sin soporte cualquiera de los dos registros o dejar la diferencia.''',
'M11q27': '''**La regla.** El servidor debe vigilar y salvaguardar los bienes y rendir cuenta oportuna (Ley 1952, art. 38, nums. 22 y 23). Ante un hurto, se **informa de inmediato** al jefe y al almacén, y se **denuncia** ante la autoridad competente; la denuncia es soporte para los trámites de la aseguradora y la baja.

**Interpretación.** La puerta forzada muestra un posible delito: esperar o actuar en silencio impide la investigación.

**En este caso.** Informa y se denuncia el hurto.

**Las trampas.** Esperar a que aparezcan; descargar del inventario sin soporte; reponer con caja menor.''',
'M11q28': '''**La regla.** Los bienes de **consumo** se controlan por **cantidades** en el **kardex**; los **devolutivos** llevan **placa** y responsable.

**Interpretación.** Es el contraste con M11q12: la silla lleva placa porque dura y se devuelve; la resma se gasta. Plaquetear consumo sería costoso e inútil.

**En este caso.** El control de las resmas se hace con el kardex (entradas, salidas, saldo).

**Las trampas.** Creer que todo bien lleva placa; inventar excepciones por gramaje; dejar el consumo sin registro.''',
}
