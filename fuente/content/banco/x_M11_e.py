# -*- coding: utf-8 -*-
"""Banco v1.4 · M11 Manejo de inventarios y almacén. Casos propios en estilo calibrado (q29-q31)."""
from _h import MQ

QS = [
MQ('M11q29', 'Llega al almacén de la Procuraduría Regional de Antioquia un pedido de 20 sillas ergonómicas compradas por contrato. Al revisarlas, el auxiliar encuentra que 4 tienen el espaldar roto. El proveedor insiste en que firme el acta de recibo a satisfacción por las 20 y promete cambiar las dañadas la semana siguiente.',
   'Considerando el ingreso de bienes al almacén y el deber de vigilancia sobre la ejecución de los contratos, lo que corresponde al auxiliar es',
  ('recibir solo las 16 en buen estado, dejar constancia de las 4 dañadas e informar al supervisor del contrato', 'Ley 1474, arts. 83 y 84: el supervisor vigila el cumplimiento.'),
  [('firmar el recibo a satisfacción por las 20 sillas, porque la promesa del proveedor de cambiar las dañadas garantiza el cumplimiento del contrato', 'Recibir a satisfacción lo defectuoso afecta a la entidad.'),
   ('rechazar las 20 sillas y devolver todo el pedido, porque un solo elemento dañado obliga a no recibir ninguno de los bienes que llegaron', 'Se reciben las conformes y se deja constancia de las demás.'),
   ('recibir las 20 sillas y reparar las 4 dañadas con recursos de la caja menor, para no demorar su entrega a las dependencias', 'Las reparaciones corresponden al proveedor.')],
  'Ley 1474 de 2011, arts. 83 y 84', lib='L1474', d=2, b=3, f='mejor',
  r='Bienes defectuosos: no se reciben a satisfacción; constancia e informe al supervisor.'),

MQ('M11q30', 'Una servidora de la Procuraduría Provincial de Pamplona renunció y su último día es el viernes. Tiene a su cargo, según su inventario individual, un computador portátil, un escritorio y una cámara fotográfica. Ella pregunta si basta con dejar los bienes en su puesto de trabajo cuando se vaya, porque el almacenista está de vacaciones.',
   'De acuerdo con los deberes de los servidores públicos sobre los bienes confiados a su cargo, usted le responde que debe',
  ('hacer la entrega formal y verificada de los bienes a quien designe la entidad y obtener el paz y salvo de su inventario individual', 'Ley 1952, art. 38, num. 23: responder por los bienes y rendir cuenta.'),
  [('dejarlos en su puesto, porque una vez presentada la renuncia la servidora deja de responder por los bienes que figuran en su inventario', 'Responde hasta que los entregue formalmente.'),
   ('llevarse la cámara a su casa y devolverla cuando regrese el almacenista, porque así evita que se pierda durante el tiempo en que el puesto queda solo', 'Los bienes no salen de la entidad sin autorización.'),
   ('entregarlos a cualquier compañero de la dependencia sin dejar constancia, porque lo importante es que los bienes queden dentro de la sede', 'La entrega debe quedar registrada.')],
  'Ley 1952 de 2019, art. 38, num. 23', lib='L1952', d=1, b=3, f='mejor',
  r='Retiro: entrega formal de los bienes a cargo y paz y salvo de inventario.'),

MQ('M11q31', 'El almacén de la Secretaría General tiene fijado un nivel mínimo de 30 resmas de papel, que es lo que se consume en un mes mientras llega un nuevo pedido. Al registrar una salida, el kardex queda en 28 resmas. El auxiliar piensa esperar a que se agoten para hacer la solicitud de compra, porque así no se acumula papel.',
   'Considerando el control de existencias de los bienes de consumo mediante el kardex, lo más adecuado es',
  ('solicitar la reposición ahora, porque el saldo quedó por debajo del mínimo fijado y el papel podría agotarse antes de que llegue', 'Kardex: el nivel mínimo indica cuándo pedir.'),
  [('esperar a que el papel se agote, porque pedir antes de tiempo genera sobrecostos de almacenamiento que la entidad debe evitar en todos los casos', 'Esperar al agotamiento deja a la entidad sin papel.'),
   ('pedir de inmediato el triple de lo habitual, porque así la entidad se asegura de no volver a quedar por debajo del mínimo en todo el año', 'Comprar de más va contra la racionalización.'),
   ('dejar de registrar salidas en el kardex hasta que llegue el pedido, porque el saldo por debajo del mínimo genera alertas que perjudican al almacén', 'El kardex debe reflejar siempre las salidas reales.')],
  'Control de existencias de bienes de consumo (kardex)', lib='', d=1, b=3, f='mejor',
  r='Saldo por debajo del mínimo: pedir la reposición a tiempo.'),
]

EX = {
'M11q29': "**La regla.** La Ley 1474 de 2011 (arts. 83 y 84) dispone que las entidades vigilen la correcta ejecución de los contratos mediante un supervisor o un interventor, quienes deben exigir la calidad de los bienes y servicios y están facultados para solicitar informes y aclaraciones al contratista. En el almacén, el ingreso de bienes se hace con verificación física de cantidad y estado frente a lo contratado, y se firma el recibo solo por lo que cumple. **Interpretación.** Firmar a satisfacción lo que llegó dañado debilita la posición de la entidad para exigir el cambio. **En este caso.** El auxiliar recibe las 16 sillas en buen estado, deja constancia escrita de las 4 dañadas y lo informa al supervisor, que exigirá al proveedor la reposición. **Las trampas.** Confiar en la promesa; rechazar todo; reparar con recursos públicos.",
'M11q30': "**La regla.** El artículo 38 de la Ley 1952 de 2019 establece como deberes de todo servidor público vigilar y salvaguardar los bienes y valores que le han sido encomendados (num. 22) y responder por la conservación de los útiles, equipos, muebles y bienes confiados a su guarda o administración y rendir cuenta oportuna de su utilización (num. 23). **Interpretación.** La responsabilidad sobre los bienes del inventario individual se extingue con la entrega formal, verificada y registrada, no con la renuncia ni con dejar los bienes en el puesto. Si el almacenista está ausente, la entidad designa a quien reciba. **En este caso.** La servidora coordina con su jefe la entrega a la persona designada, se verifica el estado y se le expide el paz y salvo. **Las trampas.** Dejar los bienes en el puesto; llevárselos; entregarlos sin constancia.",
'M11q31': "**La regla.** El kardex registra las entradas, salidas y saldos de cada bien de consumo; fijar un nivel mínimo de existencias, calculado con el consumo durante el tiempo que tarda un nuevo pedido, permite saber cuándo solicitar la reposición sin quedarse sin el bien ni comprar de más. **Interpretación.** El nivel mínimo es una alerta: cuando el saldo lo alcanza o lo baja, se pide. Esperar al agotamiento interrumpe el servicio; comprar en exceso inmoviliza recursos. **En este caso.** Con 28 resmas, por debajo de las 30 fijadas, el auxiliar debe solicitar la reposición por la cantidad habitual. **Paso a paso.** Saldo anterior − salida = 28; 28 < 30 (mínimo): generar la solicitud de pedido. **Las trampas.** Esperar a que se agote; comprar el triple; dejar de registrar salidas.",
}
