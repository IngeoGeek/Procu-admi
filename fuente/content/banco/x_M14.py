# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M14 Competencias comportamentales de la PGN (q13-q24)."""
from _h import MQ

QS = [
MQ('M14q13', 'Usted atiende la ventanilla de la Procuraduría Provincial de Armenia. Una señora pide información sobre su queja y, mientras la atiende, usted nota que también necesitará una certificación de radicación para presentarla en su EPS, aunque ella no lo ha pedido.', 'Desde la orientación al usuario (nivel B), lo más adecuado es',
  ('ofrecerle la certificación y explicarle cómo obtenerla', 'Correcto. Nivel B: anticiparse.'),
  [('responder solo lo que ella preguntó, porque atender necesidades no expresadas puede confundir al usuario y retrasar la fila', 'El nivel B exige anticiparse.'),
   ('decirle que vuelva otro día si necesita algo más', 'No se anticipa.'),
   ('expedirle de una vez la certificación y cobrarle el costo de las copias', 'Se ofrece; no se impone ni se cobra.')],
  'Diccionario de competencias PGN: orientación al usuario, nivel B', lib='DICC', d=2, b=5, f='mejor', r='Orientación al usuario B: anticiparse.', k='comp'),
MQ('M14q14', 'Su jefe en la Procuraduría Regional de Córdoba le asigna depurar una base de datos de peticiones con muchos errores. A mitad del trabajo, descubre que el sistema no deja exportar algunos campos.', 'Desde la responsabilidad con la organización (nivel C), lo más adecuado es',
  ('buscar una alternativa, avanzar con lo posible e informar al jefe el obstáculo', 'Correcto. Nivel C: busca soluciones.'),
  [('suspender la tarea y esperar a que el área de sistemas resuelva el problema, aunque tome varias semanas', 'No busca solución.'),
   ('entregar la base incompleta sin decir nada, para cumplir la fecha', 'Falta de transparencia.'),
   ('pedirle a un compañero de sistemas su usuario para exportar los campos', 'Viola la seguridad.')],
  'Diccionario de competencias PGN: responsabilidad con la organización, nivel C', lib='DICC', d=2, b=5, f='mejor', r='Responsabilidad C: resultados y soluciones.', k='comp'),
MQ('M14q15', 'En la División Administrativa, usted tiene que preparar 30 órdenes de salida. Un compañero le sugiere no revisar las firmas de recibido, porque «siempre están bien».', 'Desde la organización del trabajo (nivel C), lo más adecuado es',
  ('revisar las firmas como lo exige el procedimiento antes de tramitar', 'Correcto. Nivel C: verifica estándares de calidad.'),
  [('omitir la revisión por esta vez y revisarlas todas al final del mes, cuando haya menos trabajo en la división', 'Rompe el control.'),
   ('revisar solo las órdenes de mayor valor', 'El procedimiento aplica a todas.'),
   ('pedirle al compañero que firme que revisó por usted', 'Traslada la responsabilidad.')],
  'Diccionario de competencias PGN: organización del trabajo, nivel C', lib='DICC', d=1, b=4, f='mejor', r='Organización del trabajo C: aplicar los estándares.', k='comp'),
MQ('M14q16', 'En la Procuraduría Provincial de Ibagué cambió el procedimiento de préstamo de expedientes. A usted le parece que el anterior era más práctico.', 'Desde el cumplimiento de parámetros de trabajo (nivel D), lo más adecuado es',
  ('aplicar el procedimiento vigente', 'Correcto. Nivel D: sigue normas y procedimientos.'),
  [('seguir aplicando el procedimiento anterior hasta que alguien le exija el nuevo, porque era más práctico', 'Desconoce el vigente.'),
   ('aplicar el nuevo solo con los compañeros que lo conocen', 'Se aplica siempre.'),
   ('combinar los dos procedimientos según el caso', 'Se aplica el vigente.')],
  'Diccionario de competencias PGN: cumplimiento de parámetros de trabajo, nivel D', lib='DICC', d=1, b=3, f='mejor', r='Parámetros D: seguir el procedimiento vigente.', k='comp'),
MQ('M14q17', 'Su jefe en la Procuraduría Regional del Cauca le pide imprimir a color 200 copias de una presentación para una reunión de 15 personas.', 'Desde la gestión de recursos (nivel D), lo más adecuado es',
  ('sugerir imprimir solo las necesarias, en blanco y negro, o compartirla en digital', 'Correcto. Nivel D: programa y racionaliza.'),
  [('imprimir las 200 copias a color, porque cumplir la orden del jefe es más importante que ahorrar recursos', 'Puede sugerir la alternativa.'),
   ('imprimir solo 15 sin decirle nada al jefe', 'Debe comunicarlo.'),
   ('negarse a imprimir, porque el papel es un recurso escaso', 'Exagera.')],
  'Diccionario de competencias PGN: gestión de recursos, nivel D', lib='DICC', d=1, b=4, f='mejor', r='Gestión de recursos D: racionalizar.', k='comp'),
MQ('M14q18', 'En una prueba de elección forzada debe escoger la frase que MENOS lo identifica: «A veces dejo pasar errores pequeños para no demorar el trabajo» o «A veces pido ayuda cuando no entiendo una instrucción».', 'Pensando en las competencias del cargo, la elección más coherente como la que MENOS lo identifica es',
  ('la primera, porque dejar pasar errores va contra la organización del trabajo', 'Correcto.'),
  [('la segunda, porque pedir ayuda muestra que el servidor no domina su trabajo y eso resta puntos en la prueba', 'Pedir ayuda no es negativo.'),
   ('cualquiera de las dos, porque ninguna se relaciona con las competencias', 'La primera sí.'),
   ('ninguna, dejando el ítem en blanco', 'Perder ítems no ayuda.')],
  'Guía de pruebas PGN 2012-2013 (elección forzada); Diccionario de competencias', lib='GUIA12', d=2, b=4, f='mejor', r='En la parte negativa, marque como «menos» la conducta contraria a las competencias.', k='comp'),
MQ('M14q19', 'Un usuario de la Delegada de Instrucción está molesto porque le pidieron un documento que ya había entregado. Usted revisa y comprueba que la dependencia lo perdió.', 'Desde la orientación al usuario, lo más adecuado es',
  ('reconocer el error, buscar el documento y reportar la situación', 'Correcto. Transparencia y solución.'),
  [('decirle que seguramente no lo entregó, porque el sistema no lo muestra', 'Falta a la verdad.'),
   ('pedirle que lo traiga otra vez sin explicarle nada, porque así se resuelve más rápido el trámite que necesita', 'No reconoce el error.'),
   ('remitirlo a la oficina de quejas para que presente un reclamo', 'Traslada sin resolver.')],
  'Diccionario de competencias PGN: orientación al usuario', lib='DICC', d=2, b=5, f='mejor', r='Reconocer el error y resolver.', k='comp'),
MQ('M14q20', 'Faltan dos horas para el cierre y su jefe en la Procuraduría Provincial de Tunja le pide un informe urgente. Usted tiene otras tareas pendientes que vencen mañana.', 'Desde la responsabilidad con la organización, lo más adecuado es',
  ('priorizar el informe y acordar con el jefe la reprogramación de lo pendiente', 'Correcto.'),
  [('decirle que no puede, porque ya tiene la jornada organizada y cambiarla afectaría las tareas que vencen mañana', 'No busca solución.'),
   ('hacer el informe y dejar vencer las tareas de mañana sin avisar', 'Falta de transparencia.'),
   ('hacer el informe a medias para alcanzar a hacer todo', 'Sacrifica la calidad.')],
  'Diccionario de competencias PGN: responsabilidad con la organización', lib='DICC', d=2, b=5, f='mejor', r='Priorizar y comunicar.', k='comp'),
MQ('M14q21', 'Un compañero nuevo de la División Gestión Humana no sabe usar el sistema de radicación y comete errores. Usted conoce bien el sistema.', 'Lo más adecuado es',
  ('explicarle el procedimiento y compartirle el instructivo', 'Correcto. Trabajo colaborativo y gestión del conocimiento.'),
  [('corregir usted sus errores sin decirle nada, para que no se sienta mal ni se retrase el trabajo de la división', 'No aprende.'),
   ('informar al jefe que el compañero no sirve para el cargo', 'No es constructivo.'),
   ('dejar que aprenda solo, porque no es su responsabilidad', 'Falta compromiso.')],
  'Diccionario de competencias PGN; MIPG, gestión del conocimiento', lib='DICC', d=1, b=4, f='mejor', r='Compartir el conocimiento.', k='comp'),
MQ('M14q22', 'En la Procuraduría Regional de Sucre se agotaron las carpetas. Un proveedor conocido le ofrece a usted traerle unas «sin factura», más baratas, para salir del apuro.', 'Lo más adecuado es',
  ('rechazar la oferta y tramitar el pedido por el procedimiento del almacén', 'Correcto. Gestión de recursos y parámetros.'),
  [('aceptar la oferta, porque es más barata y así la entidad ahorra recursos en un momento de necesidad', 'Viola el procedimiento.'),
   ('aceptar y pagarlas de su bolsillo, para no afectar el presupuesto', 'Fuera del procedimiento.'),
   ('aceptar solo si el jefe autoriza de palabra', 'Sigue sin soporte.')],
  'Diccionario de competencias PGN: gestión de recursos y cumplimiento de parámetros', lib='DICC', d=1, b=4, f='mejor', r='Recursos: solo por el procedimiento.', k='comp'),
MQ('M14q23', 'Un ciudadano le dice a usted que, si le «agiliza» su trámite en la Procuraduría Provincial de Cali, le regala una tarjeta de regalo de un almacén.', 'Lo más adecuado es',
  ('rechazar la oferta, atenderlo en su turno y, si insiste, informar a su jefe', 'Correcto. Integridad y gestión transparente.'),
  [('aceptar la tarjeta, porque agilizar trámites es parte de la orientación al usuario que evalúa la prueba', 'Es una dádiva.'),
   ('rechazarla, pero adelantar su trámite como gesto de buena voluntad', 'Igual altera el orden.'),
   ('aceptarla y entregarla a la caja de la oficina', 'Sigue siendo dádiva.')],
  'Ley 1952 de 2019, art. 38; Código de Integridad', lib='L1952', d=1, b=4, f='mejor', r='No a las dádivas; mismo trato para todos.', k='comp'),
MQ('M14q24', 'En la prueba comportamental aparece la frase: «Cuando me equivoco, prefiero que mi jefe no se entere». Debe decir si lo identifica.', 'La respuesta coherente con las competencias del cargo es que esta frase',
  ('no lo identifica, porque las competencias valoran reconocer y corregir los errores', 'Correcto.'),
  [('lo identifica, porque es una reacción humana normal y la prueba valora la sinceridad del aspirante sobre todo', 'Coherencia con las competencias.'),
   ('lo identifica, porque evita conflictos con el jefe', 'No es una conducta valorada.'),
   ('no importa, porque la prueba comportamental no tiene respuestas preferidas', 'Sí las tiene.')],
  'Diccionario de competencias PGN; guía de pruebas PGN 2012-2013', lib='DICC', d=1, b=3, f='mejor', r='Reconocer errores: conducta valorada.', k='comp'),
]

EX = {
'M14q13': '''**La regla.** La **orientación al usuario** es la única competencia del cargo en **nivel B**: además de atender, el servidor **se anticipa** a las necesidades del usuario y mantiene la relación hasta lograr su satisfacción (Diccionario de competencias de la PGN).

**Interpretación.** Responder solo lo preguntado es nivel básico. Anticiparse es ver lo que el usuario va a necesitar y ofrecérselo.

**En este caso.** Le ofrece la certificación y le explica cómo pedirla.

**Las trampas.** «Responder solo lo preguntado» suena prudente, pero no es nivel B. Despacharlo no se anticipa. Expedirla sin preguntar e imponer un cobro no es servicio.''',
'M14q14': '''**La regla.** **Responsabilidad con la organización, nivel C**: el servidor dirige su trabajo a resultados y **busca soluciones** a los problemas que se presentan en las tareas asignadas (Diccionario de competencias de la PGN).

**Interpretación.** Un obstáculo técnico no detiene la tarea completa: se avanza con lo posible, se busca un camino alternativo (otra consulta, otro formato) y se informa al jefe para decidir.

**En este caso.** Busca alternativa, avanza e informa.

**Las trampas.** Esperar pasivamente. Ocultar que la base quedó incompleta. Usar credenciales ajenas viola la seguridad.''',
'M14q15': '''**La regla.** **Organización del trabajo, nivel C**: el servidor realiza sus actividades siguiendo procesos, procedimientos y estándares, y **verifica que se apliquen las normas de calidad** (Diccionario de competencias de la PGN).

**Interpretación.** El control de firmas existe para que las salidas tengan soporte. «Siempre están bien» es justo el razonamiento que permite que un error pase.

**En este caso.** Revisa todas las firmas.

**Las trampas.** Posponer la revisión, revisar solo una parte o firmar por otro: todas rompen el estándar.''',
'M14q16': '''**La regla.** **Cumplimiento de parámetros de trabajo, nivel D**: el servidor **sigue las normas y los procedimientos** en sus tareas operativas y cumple las indicaciones recibidas (Diccionario de competencias de la PGN).

**Interpretación.** Si el procedimiento nuevo parece menos práctico, se puede proponer una mejora por el canal formal, pero mientras tanto se aplica el vigente.

**En este caso.** Aplica el procedimiento nuevo.

**Las trampas.** Esperar a que se lo exijan, aplicarlo solo con algunos o mezclar procedimientos.''',
'M14q17': '''**La regla.** **Gestión de recursos, nivel D**: el servidor usa eficientemente los recursos públicos y **programa y racionaliza** los que tiene asignados (Diccionario de competencias de la PGN).

**Interpretación.** Doscientas copias a color para quince personas es un gasto innecesario. El auxiliar puede proponer alternativas al jefe, que decide.

**En este caso.** Sugiere imprimir 15 copias en blanco y negro o compartir el archivo.

**Las trampas.** Obedecer sin aportar. Cambiar la orden sin consultar. Negarse sin alternativa.''',
'M14q18': '''**La regla.** En la **elección forzada** (formato de la guía del concurso PGN 2012-2013), en la parte de frases negativas se marca la que **menos** lo identifica. Las frases se asocian a competencias.

**Interpretación.** «Dejar pasar errores para no demorar» contradice la organización del trabajo (verificar estándares de calidad). «Pedir ayuda cuando no entiende» es una conducta razonable y no contradice ninguna competencia.

**En este caso.** La que menos lo identifica es la primera.

**Las trampas.** Creer que pedir ayuda es debilidad. Pensar que las frases no se relacionan con competencias. Dejar el ítem en blanco.''',
'M14q19': '''**La regla.** La **orientación al usuario** busca resolver su necesidad con transparencia. Reconocer un error de la dependencia es parte de mantener la confianza y la relación con el usuario.

**Interpretación.** Negar el error o pedir el documento sin explicación agrega un daño al que ya causó la pérdida. Además, la pérdida de un documento es un hecho que debe reportarse (custodia, Ley 1952, art. 38, num. 6).

**En este caso.** Reconoce el error, busca el documento, reporta y ofrece la solución menos gravosa al usuario.

**Las trampas.** Culpar al usuario, ocultar el error o mandarlo a quejarse sin resolver.''',
'M14q20': '''**La regla.** **Responsabilidad con la organización**: orientar el trabajo a resultados, **priorizar** y buscar soluciones. Cuando las cargas chocan, se **comunica** para que el jefe decida prioridades.

**Interpretación.** El informe urgente es prioridad del jefe, pero las tareas que vencen mañana también importan. La respuesta madura es atender lo urgente y acordar cómo se cubre lo demás.

**En este caso.** Hace el informe y acuerda con el jefe qué se reprograma o quién apoya.

**Las trampas.** Negarse, dejar vencer en silencio o bajar la calidad.''',
'M14q21': '''**La regla.** Compartir el conocimiento y apoyar a los compañeros fortalece el trabajo de la dependencia (MIPG, gestión del conocimiento; competencias transversales de la PGN).

**Interpretación.** Corregir en silencio resuelve el error de hoy, pero el compañero seguirá cometiéndolo. Explicar y compartir el instructivo resuelve el problema de fondo.

**En este caso.** Le explica y le comparte el instructivo; si los errores afectan el servicio, informa al jefe para un plan de capacitación.

**Las trampas.** Corregir a escondidas, descalificar al compañero o desentenderse.''',
'M14q22': '''**La regla.** **Gestión de recursos** y **cumplimiento de parámetros**: los bienes se adquieren por el **procedimiento** de la entidad (pedido al almacén, contratación), con soportes. Comprar «sin factura» es salirse del procedimiento y puede ocultar irregularidades.

**Interpretación.** El ahorro aparente no compensa el riesgo: compras sin soporte, sin contrato y con un proveedor conocido del servidor.

**En este caso.** Rechaza la oferta y tramita el pedido.

**Las trampas.** «Más barato» no legaliza. Pagar de su bolsillo saca la compra del control. La autorización verbal no es soporte.''',
'M14q23': '''**La regla.** El servidor no puede recibir dádivas ni beneficios por cumplir sus funciones (Ley 1952, art. 38) y debe atender a todos en igualdad (imparcialidad). El Código de Integridad lo refuerza con la honestidad y la justicia.

**Interpretación.** «Agilizar a cambio de un regalo» es comprar un trato preferente. Rechazarlo y atenderlo en su turno es lo coherente.

**En este caso.** Rechaza, atiende en su turno y, si insiste, informa al jefe.

**Las trampas.** Confundir orientación al usuario con favoritismo. Adelantarlo «de buena voluntad» igual altera el orden. Donar la tarjeta no cambia su naturaleza.''',
'M14q24': '''**La regla.** Las competencias del cargo (responsabilidad, organización del trabajo, cumplimiento de parámetros) valoran **reconocer y corregir los errores** y comunicarlos. En las pruebas comportamentales, la **coherencia** entre las respuestas es clave.

**Interpretación.** Ocultar los errores al jefe impide corregirlos a tiempo y afecta la confianza. Es una conducta contraria a las competencias, aunque sea humana.

**En este caso.** La frase no lo identifica.

**Las trampas.** Confundir sinceridad con aceptar conductas no deseables. La prueba sí tiene conductas preferidas, asociadas a las competencias.''',
}
