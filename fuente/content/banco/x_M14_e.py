# -*- coding: utf-8 -*-
"""Banco v1.4 · M14 Competencias comportamentales de la PGN. Casos propios en estilo calibrado (q25-q28)."""
from _h import MQ

QS = [
MQ('M14q25', 'Un auxiliar administrativo atiende la ventanilla de la Procuraduría Provincial de Barbosa. Un ciudadano mayor pide un certificado y el auxiliar nota que, por la información que trae, también necesitará una constancia de otra dependencia para terminar su trámite en una entidad distinta. El ciudadano no lo ha preguntado.',
   'Considerando la competencia de orientación al usuario en el nivel exigido para el cargo, la conducta que mejor la refleja es',
  ('entregar el certificado y advertirle que también necesitará la constancia, explicándole en qué dependencia y cómo puede pedirla', 'Orientación al usuario B: anticiparse a las necesidades.'),
  [('entregar el certificado sin comentar nada más, porque informar sobre trámites que el ciudadano no pidió excede las funciones de la ventanilla', 'El nivel B pide anticiparse a la necesidad.'),
   ('tramitar por su cuenta la constancia en la otra dependencia, aunque no esté autorizado, para que el ciudadano no tenga que hacer nada más', 'Anticiparse no es saltarse el procedimiento.'),
   ('decirle que vuelva otro día con todas sus dudas por escrito, porque la orientación sobre otros trámites solo puede darse mediante petición formal', 'Se puede orientar en el momento.')],
  'Diccionario de competencias PGN: orientación al usuario, nivel B', lib='DICC', d=1, b=5, f='mejor', k='comp',
  r='Orientación al usuario B: anticiparse a lo que el ciudadano va a necesitar.'),

MQ('M14q26', 'Al terminar el año, a la División Administrativa le sobran recursos de un rubro de papelería. Un compañero propone comprar elementos que nadie ha pedido para no «perder» el presupuesto. La auxiliar encargada del almacén revisa el kardex y encuentra que hay existencias suficientes para los próximos seis meses.',
   'De acuerdo con la competencia de gestión de recursos en el nivel exigido para el cargo, la conducta más adecuada de la auxiliar es',
  ('informar que hay existencias suficientes y que la compra no responde a una necesidad, para no comprometer recursos sin razón', 'Gestión de recursos D: programar y racionalizar.'),
  [('apoyar la compra, porque el presupuesto que no se ejecuta al final del año se pierde y eso afecta la evaluación de gestión de la división', 'Racionalizar implica no gastar sin necesidad.'),
   ('comprar la mitad de lo propuesto, porque así se ejecuta parte del presupuesto sin que las existencias del almacén crezcan demasiado', 'La compra sigue sin responder a una necesidad.'),
   ('guardar silencio, porque las decisiones de compra son del jefe y la auxiliar no debe opinar sobre el uso de los recursos de la entidad', 'Aportar la información del kardex es parte de su labor.')],
  'Diccionario de competencias PGN: gestión de recursos, nivel D', lib='DICC', d=1, b=5, f='mejor', k='comp',
  r='Gestión de recursos D: comprar según necesidad, no para ejecutar.'),

MQ('M14q27', 'Un auxiliar nota que una compañera de su dependencia archiva los expedientes sin foliar y sin la hoja de control que exige el procedimiento de gestión documental. Ella le dice que así es más rápido y que nadie revisa. El auxiliar tiene buena relación con ella y no quiere incomodarla.',
   'Considerando la competencia de organización del trabajo en el nivel exigido para el cargo, la conducta que mejor la refleja es',
  ('recordarle con respeto el procedimiento y ofrecerle ayuda para aplicarlo y, si persiste en esa práctica, informarlo al jefe', 'Organización del trabajo C: verificar la aplicación de las normas de calidad.'),
  [('no decir nada, porque cada servidor responde solo por la calidad de su propio trabajo y no por la forma en que trabajan sus compañeros', 'El nivel C incluye verificar en las actividades de los compañeros.'),
   ('imitar la forma de trabajo de su compañera, porque si nadie revisa el procedimiento, no hay razón para seguirlo de manera estricta', 'Las normas se asumen con disciplina, se revisen o no.'),
   ('foliar a escondidas los expedientes que ella archive, para que el problema se resuelva sin necesidad de incomodarla', 'Ocultar el problema no corrige la práctica.')],
  'Diccionario de competencias PGN: organización del trabajo, nivel C', lib='DICC', d=2, b=5, f='mejor', k='comp',
  r='Organización del trabajo C: aplicar y verificar los estándares, también en el equipo.'),

MQ('M14q28', 'A un auxiliar le asignan conciliar el inventario de la sede con el sistema. Encuentra diferencias que no sabe explicar. Su jefe está de vacaciones y el plazo para entregar el informe vence en tres días. Un compañero le sugiere entregar el informe sin mencionar las diferencias, para cumplir a tiempo.',
   'De acuerdo con la competencia de responsabilidad con la organización en el nivel exigido para el cargo, la conducta más adecuada es',
  ('buscar la causa de las diferencias con quien pueda orientarlo y entregar a tiempo el informe con ellas explicadas o señaladas', 'Responsabilidad C: orientarse a resultados y buscar soluciones.'),
  [('entregar el informe sin las diferencias, porque cumplir el plazo es lo más importante y las inconsistencias pueden aclararse en otra oportunidad', 'Ocultar las diferencias no es un resultado responsable.'),
   ('esperar a que el jefe regrese de vacaciones para preguntarle, aunque se venza el plazo, porque sin su aprobación no puede tomar ninguna decisión', 'Puede buscar orientación y avanzar.'),
   ('pedir que reasignen la tarea a otra persona, porque no es su responsabilidad resolver diferencias que se originaron antes de que le asignaran el trabajo', 'El nivel C pide asumir y buscar solución.')],
  'Diccionario de competencias PGN: responsabilidad con la organización, nivel C', lib='DICC', d=2, b=5, f='mejor', k='comp',
  r='Responsabilidad C: cumplir el resultado y buscar solución, sin ocultar problemas.'),
]

EX = {
'M14q25': "**La regla.** El diccionario de competencias de la PGN exige para el cargo la orientación al usuario en el nivel B, cuya conducta asociada es anticiparse a las necesidades de los usuarios internos y externos y mantener la relación hasta lograr su satisfacción. **Interpretación.** Anticiparse es advertir lo que el usuario va a necesitar y darle la información para lograrlo, siempre dentro de las funciones y los procedimientos; no es hacer trámites ajenos sin autorización. **En este caso.** El auxiliar entrega el certificado y explica al ciudadano que necesitará la constancia, en qué dependencia la pide y qué requisitos tiene. **Las trampas.** Limitarse a lo pedido; saltarse el procedimiento con buena intención; exigir una petición formal para orientar.",
'M14q26': "**La regla.** El diccionario de competencias de la PGN exige para el cargo la gestión de recursos en el nivel D, que se manifiesta en programar y racionalizar los recursos asignados, usándolos con eficiencia. **Interpretación.** Racionalizar es comprar lo necesario, cuando se necesita y en la cantidad que se necesita. Ejecutar presupuesto sin una necesidad real contradice ese comportamiento y los principios de economía y eficiencia. **En este caso.** La auxiliar aporta el dato del kardex: hay existencias para seis meses, y por tanto la compra no se justifica. La decisión final es del jefe, pero con información completa. **Las trampas.** Gastar para no perder el presupuesto; comprar «la mitad»; callar información relevante.",
'M14q27': "**La regla.** El diccionario de competencias de la PGN exige para el cargo la organización del trabajo en el nivel C: verifica que se apliquen las normas de calidad en sus actividades y en las de sus compañeros, y asume las normas con disciplina. **Interpretación.** La calidad es responsabilidad del equipo; advertir con respeto una desviación y ofrecer ayuda es la conducta esperada, y si persiste, se informa por el canal regular. **En este caso.** El auxiliar le recuerda a su compañera que la foliación y la hoja de control son obligatorias, le ofrece apoyo y, si no cambia, lo comunica al jefe. **Las trampas.** Creer que solo responde por su trabajo; seguir el mal ejemplo; corregir a escondidas.",
'M14q28': "**La regla.** El diccionario de competencias de la PGN exige para el cargo la responsabilidad con la organización en el nivel C: dirige su trabajo a resultados y busca solución a los problemas que le asignan. **Interpretación.** Un resultado responsable es oportuno y veraz: cumplir el plazo ocultando inconsistencias traslada el problema y puede afectar la entidad. Buscar orientación con otros compañeros o con quien reemplaza al jefe es parte de buscar solución. **En este caso.** El auxiliar investiga la causa (traslados no registrados, bajas, errores de digitación), consulta a quien pueda orientarlo y entrega el informe a tiempo con las diferencias explicadas o señaladas como pendientes. **Las trampas.** Ocultar las diferencias; dejar vencer el plazo; devolver la tarea.",
}
