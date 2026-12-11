# -*- coding: utf-8 -*-
"""Banco v1.5 · M14 Competencias comportamentales. Casos propios de juicio situacional (q35-q40).
Las conductas se valoran con las competencias del cargo; cuando el caso toca un deber legal, se cita la norma verificada
(Ley 1952 de 2019, art. 38, nums. 5 y 6)."""
from _h import MQ

QS = [
MQ('M14q35', 'El jefe de la Procuraduría Provincial de Pamplona le escribe al auxiliar a las 4:00 p. m.: «Necesito para mañana el consolidado de las quejas del periodo». El auxiliar no sabe si el jefe se refiere al trimestre o al semestre, ni si quiere solo las recibidas o también las resueltas. Las dos versiones toman tiempos muy distintos.',
   'De acuerdo con las competencias comportamentales esperadas de un auxiliar frente a una instrucción que no es clara, la conducta más adecuada es',
  ('preguntarle al jefe de inmediato, en forma breve, el periodo y el tipo de quejas, y empezar por la parte común a las dos versiones', 'Aclarar a tiempo evita reprocesos y cumple el plazo.'),
  [('hacer el consolidado del trimestre con las quejas recibidas, porque es lo más rápido, y explicar al día siguiente por qué eligió esa versión', 'Suponer lo más cómodo arriesga entregar algo que no sirve.'),
   ('esperar a que el jefe le dé más detalles por su cuenta, porque no es apropiado que un auxiliar cuestione las instrucciones de su superior', 'Preguntar para aclarar no es cuestionar la instrucción.'),
   ('hacer las dos versiones completas trabajando toda la noche, para que el jefe escoja la que prefiera sin necesidad de preguntarle nada', 'Duplica el trabajo cuando una pregunta breve lo resolvía.')],
  'Competencias comportamentales: orientación a resultados y comunicación', lib='DICC', d=1, b=3, f='mejor', k='comp',
  r='Instrucción ambigua: preguntar pronto y en concreto, y avanzar en lo común.'),

MQ('M14q36', 'Un ciudadano llega molesto a la ventanilla de la Procuraduría Regional del Huila porque su queja lleva un mes sin respuesta, y empieza a gritarle al auxiliar frente a otros usuarios. No hay amenazas ni agresión física, pero el tono es ofensivo. El auxiliar tiene a mano el sistema para consultar el estado del trámite.',
   'De acuerdo con las competencias comportamentales esperadas de un auxiliar en la atención al ciudadano, la conducta más adecuada es',
  ('mantener la calma, pedirle con respeto que baje el tono para poder ayudarle, consultar el estado del trámite y explicarle qué sigue', 'Autocontrol y orientación al ciudadano: atender el motivo real del reclamo.'),
  [('responderle con firmeza en el mismo tono, para que los demás usuarios vean que el servidor no se deja intimidar por ningún ciudadano', 'Responder con agresividad escala el conflicto.'),
   ('suspender la atención y pedirle que vuelva otro día, porque un servidor no está obligado a atender a una persona que levanta la voz', 'El mal genio no basta para negar la atención.'),
   ('llamar de inmediato a la Policía para que lo retire de la sede, porque gritar en una entidad pública ya constituye un delito contra el servidor', 'Sin amenaza ni agresión, la medida es desproporcionada.')],
  'Competencias comportamentales: orientación al usuario y autocontrol', lib='DICC', d=1, b=3, f='mejor', k='comp',
  r='Usuario alterado: calma, respeto, pedir que baje el tono y resolver el motivo.'),

MQ('M14q37', 'En el grupo personal de WhatsApp de los auxiliares de la Procuraduría Provincial de Ocaña, un compañero comparte una foto de la primera página de un expediente disciplinario en curso, con el nombre del investigado, y escribe: «miren quién cayó». Otros responden con bromas. La auxiliar ve el mensaje esa noche.',
   'De acuerdo con los deberes de los servidores frente a la información a la que acceden por sus funciones, la conducta más adecuada es',
  ('pedirle al compañero que borre la foto, no reenviarla ni comentarla, y poner el hecho en conocimiento del jefe para que se tomen las medidas', 'Ley 1952, art. 38, nums. 5 y 6: custodia y uso debido de la información.'),
  [('no hacer nada, porque el grupo es personal y lo que se comparte allí no tiene ninguna relación con los deberes de los servidores de la provincial', 'El medio personal no cambia la naturaleza de la información.'),
   ('salirse del grupo en silencio, porque así evita quedar involucrada si alguien después pregunta quién vio la foto del expediente', 'Salirse no evita que la información siga circulando.'),
   ('reenviar la foto al jefe por el mismo grupo, para que todos sepan que ella informó y nadie más repita la conducta en el futuro', 'Reenviarla multiplica la exposición del documento.')],
  'Ley 1952 de 2019, art. 38, nums. 5 y 6; competencias: manejo de la información', lib='L1952', d=2, b=3, f='mejor', k='comp',
  r='Información reservada en un chat: pedir que se borre, no difundir e informar al jefe.'),

MQ('M14q38', 'El auxiliar preparó con dos compañeros el inventario documental de la Procuraduría Provincial de Fusagasugá. En el comité, el procurador provincial felicita solo al auxiliar, porque fue quien presentó el informe, y propone destacarlo en la intranet. Los compañeros hicieron la mitad del trabajo.',
   'De acuerdo con las competencias comportamentales esperadas de un auxiliar que trabaja en equipo, la conducta más adecuada es',
  ('agradecer la felicitación y aclarar en ese momento que el inventario lo hicieron los tres, para que el reconocimiento incluya a sus compañeros', 'Trabajo en equipo: reconocer el aporte de los demás.'),
  [('aceptar la felicitación en silencio y luego invitar a sus compañeros a un café, para compensarlos en privado sin contradecir al procurador provincial', 'Un gesto privado no corrige el reconocimiento público incompleto.'),
   ('aceptar la felicitación, porque quien presenta el informe es quien asume la responsabilidad del resultado y por eso merece el reconocimiento', 'Presentar no es hacer todo el trabajo.'),
   ('rechazar la felicitación frente a todos, porque en el sector público no deben destacarse los logros de los servidores ante sus superiores', 'Reconocer logros es legítimo; lo que se pide es que sea completo.')],
  'Competencias comportamentales: trabajo en equipo y honestidad', lib='DICC', d=1, b=3, f='mejor', k='comp',
  r='Reconocimiento por trabajo de equipo: aclarar que fue de todos.'),

MQ('M14q39', 'Una compañera de la Procuraduría Regional de Risaralda le pide al auxiliar su opinión sobre el borrador de un informe que entregará al día siguiente. El auxiliar encuentra que el informe tiene buena estructura, pero dos cifras no coinciden con la base de datos y el asunto no dice de qué trata el documento.',
   'De acuerdo con las competencias comportamentales esperadas de un auxiliar en sus relaciones con los compañeros, la conducta más adecuada es',
  ('señalarle lo que está bien y las dos cifras y el asunto que conviene corregir, con ejemplos concretos y en un tono respetuoso', 'Retroalimentación útil: concreta, oportuna y respetuosa.'),
  [('decirle que el informe está muy bien, para no desanimarla un día antes de la entrega, y dejar que el jefe detecte los errores después', 'Callar los errores no ayuda a la compañera ni a la entidad.'),
   ('corregir él mismo las cifras y el asunto en el archivo de la compañera, sin decirle nada, para evitarle la molestia de hacerlo', 'Cambiar el trabajo ajeno sin informar genera confusión.'),
   ('comentar los errores del informe con el resto del equipo antes de hablar con ella, para saber si los demás también los notan', 'Exponer los errores a terceros afecta la relación de trabajo.')],
  'Competencias comportamentales: relaciones interpersonales y colaboración', lib='DICC', d=1, b=3, f='mejor', k='comp',
  r='Retroalimentación: lo bueno, lo que hay que corregir, concreto y con respeto.'),

MQ('M14q40', 'Un compañero de la auxiliar envió por error a un ciudadano la respuesta que correspondía a otra persona, con su nombre y dirección. Al darse cuenta, le dice a la auxiliar: «No le cuentes a nadie; si nadie se queja, aquí no pasó nada». La auxiliar sabe que el error expone datos de un tercero.',
   'De acuerdo con las competencias comportamentales y los deberes de los servidores, la conducta más adecuada de la auxiliar es',
  ('animarlo a informar de inmediato al jefe para que se tomen medidas, y si él no lo hace, informarlo ella por el canal correspondiente', 'Integridad: los errores que afectan a terceros se informan y corrigen.'),
  [('guardar silencio, porque el error no fue de ella y denunciar a un compañero de trabajo afecta el clima laboral de toda la dependencia', 'El silencio deja sin atender la exposición de los datos.'),
   ('llamar ella misma al ciudadano que recibió la respuesta equivocada y pedirle que la destruya, sin informar a nadie más de la provincial', 'Actuar sola y en secreto no corrige ni deja registro del incidente.'),
   ('esperar a ver si alguien presenta una queja, porque solo entonces existe un daño real que justifique informar el error al jefe', 'El riesgo para el tercero existe desde el envío.')],
  'Competencias comportamentales: compromiso con la organización e integridad', lib='DICC', d=2, b=3, f='mejor', k='comp',
  r='Error que expone datos de terceros: se informa y se corrige, no se oculta.'),
]

EX = {
'M14q35': "**La regla.** En las pruebas de competencias comportamentales se valora la conducta que logra el resultado esperado con calidad y a tiempo, usando los canales adecuados. **Interpretación.** Ante una instrucción ambigua, una pregunta breve y oportuna es parte de la orientación a resultados: evita entregar algo que no sirve o duplicar el trabajo. Mientras llega la respuesta, se avanza en lo que es común a las dos versiones. **En este caso.** El auxiliar debe preguntar de inmediato el periodo y el tipo de quejas, y empezar por los datos que servirán en cualquier caso. **Las trampas.** Escoger la versión más cómoda; quedarse quieto por temor a preguntar; hacer las dos versiones completas a costa de tiempo y recursos.",
'M14q36': "**La regla.** Los servidores deben dar trato respetuoso, considerado y diligente a todas las personas (Ley 1437 de 2011, art. 7, num. 1), y el ciudadano también tiene el deber de obrar con respeto. En el juicio situacional se valoran el autocontrol y la orientación al ciudadano. **Interpretación.** El enojo del usuario suele tener una causa real; atenderla calma la situación. Pedir con respeto que baje el tono es poner un límite sin romper la atención. La Policía se reserva para amenazas o agresiones. **En este caso.** El auxiliar consulta el trámite y explica qué sigue. **Las trampas.** Responder en el mismo tono; suspender la atención; acudir a la fuerza pública de forma desproporcionada.",
'M14q37': "**La regla.** La Ley 1952 de 2019, art. 38, nums. 5 y 6, impone a los servidores utilizar la información a que tengan acceso por razón de su función solo para los fines a que está afecta, y custodiar la documentación que conserven por razón de su cargo, impidiendo su sustracción, divulgación o uso indebido. **Interpretación.** Un expediente en curso tiene reserva y datos personales; compartirlo en un grupo personal es una divulgación indebida. Quien lo advierte actúa para detener la difusión y lo informa por el canal debido. **En este caso.** La auxiliar pide que se borre, no la reenvía y avisa al jefe. **Las trampas.** Creer que el chat personal está fuera de los deberes; salirse en silencio; reenviar la foto.",
'M14q38': "**La regla.** En el juicio situacional se valoran el trabajo en equipo (reconocer y valorar el aporte de los demás) y la honestidad. **Interpretación.** Aceptar solo un reconocimiento que corresponde a varios desconoce el aporte de los compañeros y debilita la confianza del equipo. Aclararlo en el mismo espacio en que se hizo la felicitación es la forma más simple de corregirlo, sin contradecir al superior en forma irrespetuosa. **En este caso.** El auxiliar agradece y precisa que el trabajo fue de los tres. **Las trampas.** Compensar en privado; justificarse en que fue quien presentó; rechazar todo reconocimiento.",
'M14q39': "**La regla.** En el juicio situacional se valoran las relaciones interpersonales y la colaboración: dar información útil, a tiempo y con respeto. **Interpretación.** Una buena retroalimentación reconoce lo que funciona y señala con precisión lo que se debe corregir, para que la otra persona decida. Callar los errores o corregir a escondidas no ayuda; exponerlos ante terceros afecta la relación. **En este caso.** El auxiliar le muestra las dos cifras que no cuadran con la base y le sugiere un asunto que diga de qué trata el informe. **Las trampas.** Elogiar sin decir la verdad; cambiar el documento ajeno; comentarlo primero con otros.",
'M14q40': "**La regla.** La Ley 1952 de 2019, art. 38, nums. 5 y 6, obliga a custodiar la información y a impedir su uso indebido, y en el juicio situacional se valoran la integridad y el compromiso con la organización. **Interpretación.** Una respuesta enviada a la persona equivocada expone datos de un tercero; ocultarlo impide que la entidad tome medidas para contener el daño. Lo primero es animar al compañero a informar; si no lo hace, la auxiliar lo informa por el canal correspondiente. **En este caso.** La conducta correcta combina lealtad y honestidad. **Las trampas.** Guardar silencio por el clima laboral; resolver sola y sin registro; esperar a que haya una queja.",
}
