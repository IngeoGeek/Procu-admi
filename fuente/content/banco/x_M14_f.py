# -*- coding: utf-8 -*-
"""Banco v1.5 · M14 Competencias comportamentales. Casos propios de juicio situacional (q29-q34).
Las conductas se valoran con las competencias del cargo; cuando el caso toca un deber legal, se cita la norma verificada
(Ley 1952 de 2019, art. 38, nums. 5 y 6; Decreto Ley 262 de 2000, art. 14)."""
from _h import MQ

QS = [
MQ('M14q29', 'La Procuraduría Provincial de Florencia empezó a usar un nuevo sistema de radicación electrónica, y el jefe anunció que el libro físico de radicación se cierra. Un auxiliar, desconfiado del sistema, sigue anotando a mano cada documento en un cuaderno propio «por si acaso», lo que le toma media hora diaria y a veces le genera números que no coinciden con los del sistema.',
   'De acuerdo con las competencias comportamentales esperadas de un auxiliar frente a los cambios en los procedimientos, la conducta más adecuada es',
  ('usar el sistema nuevo como único registro, capacitarse en él y reportar las fallas que encuentre por el canal de soporte establecido', 'Adaptarse al cambio y proponer mejoras por el canal formal.'),
  [('seguir con el cuaderno propio en paralelo, porque un registro personal adicional protege a la dependencia de las fallas que tenga el sistema nuevo', 'Un registro paralelo no oficial genera inconsistencias y duplica trabajo.'),
   ('volver al libro físico mientras el sistema demuestra que funciona, y dejar que los demás compañeros prueben primero la herramienta', 'Desconoce la decisión del jefe y retrasa la adopción del cambio.'),
   ('usar el sistema nuevo y guardar en su correo personal una copia de cada radicado, para tener un respaldo fuera de la entidad', 'Sacar información de la entidad a cuentas personales no es un respaldo válido.')],
  'Competencias comportamentales: adaptación al cambio y cumplimiento de parámetros', lib='DICC', d=1, b=3, f='mejor', k='comp',
  r='Ante un cambio: adoptarlo, aprender y reportar fallas por el canal formal.'),

MQ('M14q30', 'Un vecino de la auxiliar de la Procuraduría Provincial de Mompox la busca un sábado y le pregunta cómo va la investigación disciplinaria que la provincial adelanta contra el alcalde, porque «el pueblo quiere saber». La auxiliar ha visto el expediente en la oficina y conoce que se acaba de decretar una prueba que aún no se ha practicado.',
   'De acuerdo con los deberes de los servidores frente a la información a la que acceden por sus funciones, la conducta más adecuada es',
  ('no darle información del expediente y explicarle con amabilidad que puede pedirla por escrito a la provincial, que decidirá qué puede entregarse', 'Ley 1952, art. 38, nums. 5 y 6: la información reservada se usa solo para sus fines.'),
  [('contarle solo lo general, sin mencionar la prueba decretada, porque la comunidad tiene derecho a conocer las actuaciones que se adelantan contra el alcalde', 'Aun lo general de un expediente lo decide la entidad, no la servidora.'),
   ('contarle todo, porque la investigación es contra un servidor público y por eso la información es pública desde el primer momento', 'La actuación disciplinaria tiene etapas con reserva.'),
   ('decirle que no sabe nada del caso, aunque sí lo conozca, para no tener problemas con el vecino ni con su jefe en la provincial', 'Mentir no es necesario: basta con orientarlo al canal formal.')],
  'Ley 1952 de 2019, art. 38, nums. 5 y 6; competencias: manejo de la información', lib='L1952', d=2, b=3, f='mejor', k='comp',
  r='Información del expediente: no se comenta; se orienta al canal formal.'),

MQ('M14q31', 'En plena jornada, frente a varios ciudadanos que esperan turno, un compañero le reclama a gritos al auxiliar de la Procuraduría Regional del Cauca porque, según él, le dejó a su cargo una tarea que no le correspondía. El auxiliar considera que el reclamo es injusto, porque el reparto lo hizo el coordinador por escrito.',
   'De acuerdo con las competencias comportamentales de relaciones interpersonales y trabajo en equipo, la conducta más adecuada del auxiliar es',
  ('pedirle con calma que conversen en privado, aclarar allí el reparto escrito y, si no se resuelve, acudir juntos al coordinador', 'Maneja el conflicto con respeto, en privado y por el canal adecuado.'),
  [('responderle en el mismo tono frente a los ciudadanos, para dejar claro que el reparto lo hizo el coordinador y no él', 'Escalar el conflicto en público afecta el servicio y la imagen de la entidad.'),
   ('quedarse callado y hacer él mismo la tarea discutida, para evitar cualquier problema con su compañero en el futuro', 'Evitar el conflicto deja sin aclarar el reparto y lo repite.'),
   ('enviar un correo a toda la regional con el reparto escrito adjunto, para que todos los compañeros vean que el reclamo no tenía razón', 'Exponer al compañero ante todos agrava el conflicto.')],
  'Competencias comportamentales: relaciones interpersonales y trabajo en equipo', lib='DICC', d=1, b=3, f='mejor', k='comp',
  r='Conflicto con un compañero: en privado, con calma y, si hace falta, ante el jefe.'),

MQ('M14q32', 'Un auxiliar de la Procuraduría Provincial de Santa Marta ve en una red social una publicación con miles de reacciones que afirma, con un dato falso, que la provincial «archivó sin investigar» la queja contra un funcionario. El auxiliar sabe, por su trabajo, que la queja está en trámite, y se siente tentado a responder desde su cuenta personal con detalles del expediente.',
   'De acuerdo con las competencias de compromiso con la organización y los deberes frente a la información institucional, lo más adecuado es',
  ('no responder desde su cuenta personal e informar a su jefe para que el caso llegue a la dependencia encargada de las comunicaciones', 'Decreto Ley 262 de 2000, art. 14: la Oficina de Prensa maneja la comunicación institucional.'),
  [('responder desde su cuenta personal con los detalles del expediente, porque así corrige de inmediato el dato falso sobre la entidad', 'Revela información del expediente y habla por la entidad sin estar autorizado.'),
   ('responder desde su cuenta personal sin dar detalles, diciendo que él trabaja allí y que la queja sigue abierta en la provincial', 'Aun sin detalles, habla en nombre de la entidad sin autorización.'),
   ('no hacer nada ni informar a nadie, porque lo que se publica en redes sociales no tiene ninguna relación con el trabajo de la entidad', 'Omitir el aviso deja sin atender un dato falso sobre la entidad.')],
  'Decreto Ley 262 de 2000, art. 14; Ley 1952 de 2019, art. 38, num. 5', lib='D262', d=2, b=3, f='mejor', k='comp',
  r='Dato falso sobre la entidad en redes: no responder a título personal; avisar para que responda la entidad.'),

MQ('M14q33', 'Un viernes a las 4 p. m., la Oficina Jurídica de la Procuraduría Regional del Valle pide por correo institucional a la auxiliar de correspondencia el número de radicado y la fecha de recibo de una tutela, porque debe contestarla ese día. El jefe de la auxiliar está en una audiencia y no contesta. El dato está en el sistema de radicación, al que ella tiene acceso.',
   'De acuerdo con las competencias de colaboración y orientación a resultados esperadas de un auxiliar, la conducta más adecuada es',
  ('enviar el dato por correo institucional a la Oficina Jurídica y dejar informado a su jefe, porque es información de trabajo de la entidad', 'Colabora con otra dependencia y mantiene informado al jefe.'),
  [('esperar a que el jefe salga de la audiencia para pedirle permiso, aunque la tutela venza antes de que él pueda contestar', 'Retener un dato de trabajo deja vencer un término de la entidad.'),
   ('pedir a la Oficina Jurídica que radique una petición formal para entregarle el dato dentro de los términos ordinarios', 'Entre dependencias de la misma entidad no se exige una petición.'),
   ('enviar el dato desde su correo personal, para que la solicitud no quede registrada en el correo institucional de la dependencia', 'La comunicación oficial va por el correo institucional.')],
  'Competencias comportamentales: colaboración y orientación a resultados', lib='DICC', d=1, b=3, f='mejor', k='comp',
  r='Dato urgente que pide otra dependencia: entréguelo por el canal institucional e informe a su jefe.'),

MQ('M14q34', 'La Oficina de Control Interno encontró que 14 de los 50 documentos que el auxiliar de la Procuraduría Provincial de Yopal clasificó en el semestre quedaron en series que no correspondían según la tabla de retención. En la reunión de cierre, el auxiliar siente que el informe lo deja mal ante sus compañeros.',
   'De acuerdo con la competencia de aprendizaje continuo y la responsabilidad frente a la calidad del trabajo, la conducta más adecuada es',
  ('analizar los casos observados, pedir orientación al área de gestión documental, corregir la clasificación y ajustar su forma de trabajar', 'Asume el error, aprende y corrige.'),
  [('pedir que se retire el informe, porque los errores de clasificación son comunes en todas las dependencias y la tabla de retención es difícil de aplicar', 'Negar el hallazgo impide corregirlo.'),
   ('corregir en silencio los 14 documentos y no volver a hablar del tema, para que el informe no quede como antecedente suyo', 'Corrige lo puntual pero no la causa ni la forma de trabajar.'),
   ('atribuir los errores al anterior auxiliar que le dejó la tabla de retención, aunque fue él quien clasificó los documentos', 'Trasladar la culpa no corrige ni aprende.')],
  'Competencias comportamentales: aprendizaje continuo y responsabilidad', lib='DICC', d=1, b=3, f='mejor', k='comp',
  r='Hallazgo sobre su trabajo: analizar, pedir orientación, corregir y ajustar.'),
]

EX = {
'M14q29': "**La regla.** Las competencias comportamentales del cargo valoran la adaptación a los cambios en los procedimientos y el cumplimiento de los parámetros de trabajo vigentes. Cuando la entidad adopta una herramienta nueva, el servidor la usa, se capacita y reporta las fallas por el canal formal, en lugar de mantener métodos propios. **Interpretación.** Un registro paralelo no oficial no protege a la entidad: crea dos versiones de la verdad, duplica trabajo y produce números que no coinciden. **En este caso.** El auxiliar usa solo el sistema nuevo y, si falla, lo reporta a soporte y a su jefe. **Las trampas.** Mantener el cuaderno «por si acaso»; volver al libro físico contra la decisión del jefe; sacar copias a un correo personal.",
'M14q30': "**La regla.** La Ley 1952 de 2019, art. 38, num. 5, obliga a utilizar la información reservada a la que se tenga acceso por razón de la función solo para los fines a que está afecta, y el num. 6 obliga a custodiar y cuidar la documentación e información que por razón del empleo se conserve bajo cuidado o a la que se tenga acceso. **Interpretación.** No es la servidora quien decide qué parte de un expediente puede darse a conocer: eso lo decide la entidad ante una solicitud formal, según las reglas de reserva. **En este caso.** Lo adecuado es no comentar el expediente y orientar al vecino para que pida información por escrito. **Las trampas.** Dar «solo lo general»; creer que todo es público por tratarse de un alcalde; mentir cuando basta con orientar.",
'M14q31': "**La regla.** Las competencias de relaciones interpersonales y trabajo en equipo valoran manejar los desacuerdos con respeto, en el espacio adecuado y por el canal que corresponde, sin afectar el servicio. **Interpretación.** Un reclamo hecho en público no se resuelve respondiendo en el mismo tono; tampoco se resuelve callando, porque el malentendido sobre el reparto se repetirá. **En este caso.** El auxiliar propone hablar en privado, muestra el reparto escrito y, si no hay acuerdo, acuden al coordinador, que es quien hizo el reparto. **Las trampas.** Responder a gritos ante los ciudadanos; asumir la tarea para evitar el problema; exponer al compañero con un correo masivo.",
'M14q32': "**La regla.** El Decreto Ley 262 de 2000, art. 14, asigna a la Oficina de Prensa de la Procuraduría las funciones de comunicación institucional. La Ley 1952 de 2019, art. 38, num. 5, obliga a usar la información reservada a la que se accede por la función solo para sus fines. **Interpretación.** El compromiso con la organización no se demuestra defendiéndola a título personal en redes, sino haciendo llegar el problema a quien tiene la función de comunicar. **En este caso.** El auxiliar no publica nada y avisa a su jefe para que el asunto llegue a la dependencia encargada. **Las trampas.** Revelar detalles; hablar en nombre de la entidad sin autorización aunque sea sin detalles; ignorar un dato falso sobre la entidad.",
'M14q33': "**La regla.** Las competencias de colaboración y orientación a resultados valoran apoyar a otras dependencias para que la entidad cumpla sus términos, por los canales institucionales y manteniendo informado al jefe. **Interpretación.** El radicado y la fecha de recibo de una tutela son información de trabajo de la propia entidad; compartirlos con la Oficina Jurídica no exige permiso previo ni una petición formal, y retenerlos puede hacer vencer el término de la tutela. **En este caso.** La auxiliar responde por correo institucional con el dato y deja informado a su jefe. **Las trampas.** Esperar el permiso hasta que venza el término; exigir una petición entre dependencias; usar el correo personal.",
'M14q34': "**La regla.** La competencia de aprendizaje continuo valora reconocer los errores propios, buscar orientación para corregirlos y ajustar la forma de trabajar. La responsabilidad frente a la calidad del trabajo implica corregir tanto el resultado como la causa. **Interpretación.** Un hallazgo de control interno es una oportunidad de mejora, no un ataque personal. Corregir en silencio arregla los 14 documentos pero no evita que el error se repita. **En este caso.** El auxiliar revisa los casos, consulta a gestión documental, corrige la clasificación y cambia su método. **Las trampas.** Negar el hallazgo; corregir sin aprender; culpar a otro.",
}
