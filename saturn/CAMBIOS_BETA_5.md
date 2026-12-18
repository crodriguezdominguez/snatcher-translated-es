# Revisiones de traducción — Saturn 1.0-beta.5

Esta revisión mantiene el número de versión beta 5 y sustituye los parches anteriores de esa beta. Los parches se aplican a las pistas japonesas originales, no a imágenes ya parcheadas.

## Puntuación visible en el aviso de ficción

Se mantiene **1.0-beta.5**. Se corrige el renderizado del aviso rojo al comenzar una partida. El texto fuente ya contenía los tres puntos finales y la coma de «personas, empresas»; el filtro de imagen usaba un umbral estrictamente superior a 96, mientras que los píxeles del punto de MS Gothic a 16 px llegan como máximo a 96. Por eso desaparecían al generar la pantalla.

El aviso usa ahora un umbral de 64: el punto conserva sus cuatro píxeles y la coma siete. Se mantienen el texto, las cinco líneas, su altura, el tamaño de letra y los márgenes. La medida y el centrado se calculan con el mismo umbral que el dibujo. El cambio se limita a este aviso, sin variar el renderizado de las páginas del diario ni de las notas.

Texto vigente:

> Esta historia es ficticia.
> Las personas, empresas y grupos
> que aparecen en ella son ficticios.
> Cualquier parecido con la realidad
> es pura coincidencia.

No cambia la traducción. La referencia inglesa comienza «This story is fiction» y termina «is purely coincidental». Es un aviso del juego dirigido al jugador, sin hablante de la historia. Las cinco filas caben en sus márgenes y los tres puntos finales y la coma permanecen presentes al generar la imagen. Se arranca la imagen final desde cero en Beetle Saturn y se captura el aviso en el fotograma 3.986: la puntuación se ve completa. Ambos xdelta reconstruyen las pistas compiladas byte a byte.

## Contraseñas de Napoleón en castellano

Esta actualización conserva **1.0-beta.5** y corrige **24 entradas** de B040, B060 y B070. Las pistas se habían traducido, pero el comparador seguía exigiendo las palabras inglesas `OVER` y `REIGN`; además, una ayuda mostraba literalmente `@REIGN@`.

| Pregunta | Respuesta que se escribe | Pista de Gaudi |
| --- | --- | --- |
| La Revolución ha... | **TERMINADO** | «La Revolución ha terminado», con «terminado» en rojo. |
| El... de los Cien Días. | **REINADO** | «reinado de los Cien Días», con «reinado» en rojo. |

Se corrigen tanto la llamada inicial como su repetición. Las ayudas de Metal Gear usan las mismas palabras, desaparecen `@REIGN@`, `OVER` y `REIGN` de esas ayudas, y se adaptan tres respuestas aproximadas: `REVOLUCION`, `TERMINO` y `REINO`. Las dos últimas reciben pistas coherentes. Las claves usan letras latinas sin tildes; las respuestas correctas no necesitan ninguna. Los demás acertijos conservan sus claves.

El anexo del parche de Mega CD también adapta las respuestas a palabras españolas —incluido `REINADO`—. Aquí se usa `TERMINADO` para conservar la frase de la ficha histórica y completarla de forma natural con «ha...». No se exige deducir una palabra inglesa a partir de una frase castellana.

### Pruebas y alcance

- Las 24 entradas caben con la fuente real: las dos fichas de Gaudi ocupan cuatro filas y como máximo 14 celdas por fila; los diálogos quedan dentro de las 20 celdas. `TERMINADO` tiene nueve letras y `REINADO` siete, dentro de las diez admitidas por el teclado.
- El comprobador del teclado valida las claves ya compiladas y sus redirecciones en **ambos bancos**, además del resto de acertijos: cero errores.
- En Beetle Saturn se ejercitan el **teclado y el comparador nativos** con las claves leídas de los bancos compilados: cuatro casos positivos (`TERMINADO` y `REINADO` en B060 y B070) y dos negativos (`REINO` y `TERMINO` frente a la clave correcta). Los seis devuelven el resultado esperado. Es un **ensayo aislado del teclado y del comparador**, no una reproducción completa de las dos llamadas dentro de la historia. El recorrido completo de ambas llamadas y su inspección visual dentro de la historia quedan pendientes.
- Pasan **63 pruebas y 4.622 comprobaciones parametrizadas**. La fuente verifica **1.794 pares y 22.373 textos**, sin errores. Se dejan de reservar pares de la fuente de diálogo para los subtítulos, que ya usan sus propios glifos: la fuente actual ocupa **61.488 bytes**, dejando intacta la reserva de memoria de la capa de subtítulos. Los dibujos de los glifos originales retenidos se siguen comprobando píxel a píxel.
- Los dos xdelta se regeneran con la misma versión y se comprueba su reconstrucción exacta de las pistas japonesas originales. Los apartados siguientes describen las revisiones anteriores de esta beta.

### Entradas modificadas y contexto

El inglés se toma de la referencia enlazada por el campo `src` de cada entrada de Saturn. Las barras separan sus filas; los colores se omiten en esta lista para facilitar la revisión. Las claves del comparador son datos de entrada, no frases pronunciadas.

1. `SAT_025_B040.json` · `24930`

   Contexto: Ficha de Gaudi → Gillian / jugador; texto documental.

   Inglés de referencia (`B040:21739`): The 1799 constitution was / published with the / proclamation "The / Revolution is over."

   Antes: La constitución de 1799 se / publicó con la proclamación / "La Revolución ha / terminado".

   Ahora: La constitución de 1799 se / publicó con la proclama: / "La Revolución ha / terminado".

2. `SAT_025_B040.json` · `25064`

   Contexto: Ficha de Gaudi → Gillian / jugador; texto documental.

   Inglés de referencia (`B040:21873`): On June 18, Blucher and / Wellington defeated him at / Waterloo. This is called / the Hundred Days' Reign.

   Antes: El 18 de junio, Blucher y / Wellington lo derrotaron en / Waterloo. A este periodo se / lo conoce como el reinado de / los Cien Días.

   Ahora: El 18 de junio, Blucher y / Wellington lo derrotaron en / Waterloo. Este fue el / reinado de los Cien Días.

3. `SAT_027_B060.json` · `11312`

   Contexto: Napoleón → Gillian; pregunta o reacción a la respuesta.

   Inglés de referencia (`B060:9512`): The revolution is?

   Antes: ¿Qué es la revolución?

   Ahora: La Revolución ha...

4. `SAT_027_B060.json` · `11325`

   Contexto: Napoleón → Gillian; pregunta o reacción a la respuesta.

   Inglés de referencia (`B060:9525`): The Hundred Days?

   Antes: ¿Los cien días?

   Ahora: El... de los Cien Días.

5. `SAT_027_B060.json` · `11422`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B060:9622`): REVOLT

   Antes: REVOLT

   Ahora: REVOLUCION

6. `SAT_027_B060.json` · `11627`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B060:9827`): ENDS

   Antes: ENDS

   Ahora: TERMINO

7. `SAT_027_B060.json` · `11634`

   Contexto: Napoleón → Gillian; pregunta o reacción a la respuesta.

   Inglés de referencia (`B060:9834`): So close...

   Antes: Tan cerca...

   Ahora: Casi... Completa la frase.

8. `SAT_027_B060.json` · `11649`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B060:9849`): OVER

   Antes: OVER

   Ahora: TERMINADO

9. `SAT_027_B060.json` · `11806`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B060:10006`): REIN

   Antes: REIN

   Ahora: REINO

10. `SAT_027_B060.json` · `11813`

   Contexto: Napoleón → Gillian; pregunta o reacción a la respuesta.

   Inglés de referencia (`B060:10013`): Look it up in a dictionary.

   Antes: Busca en el diccionario.

   Ahora: No es el reino: es el tiempo que / estuvo en el trono.

11. `SAT_027_B060.json` · `11840`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B060:10040`): REIGN

   Antes: REIGN

   Ahora: REINADO

12. `SAT_027_B060.json` · `11874`

   Contexto: Metal Gear → Gillian; ayuda para recordar la clave.

   Inglés de referencia (`B060:10074`): The Hundred Days' REIGN, remember?

   Antes: Los Cien Días del @REIGN@. La palabra es / REIGN. ¿Recuerdas?

   Ahora: El reinado de los Cien Días. Escribe / REINADO, Gillian.

13. `SAT_027_B060.json` · `11940`

   Contexto: Metal Gear → Gillian; ayuda para recordar la clave.

   Inglés de referencia (`B060:10140`): The revolution is OVER, remember?

   Antes: La revolución es OVER, ¿te acuerdas?

   Ahora: "La Revolución ha terminado". Escribe / TERMINADO, ¿recuerdas?

14. `SAT_028_B070.json` · `9504`

   Contexto: Napoleón → Gillian; pregunta o reacción a la respuesta.

   Inglés de referencia (`B070:8228`): The revolution is?

   Antes: ¿Qué es la revolución?

   Ahora: La Revolución ha...

15. `SAT_028_B070.json` · `9517`

   Contexto: Napoleón → Gillian; pregunta o reacción a la respuesta.

   Inglés de referencia (`B070:8241`): The Hundred Days?

   Antes: ¿Los cien días?

   Ahora: El... de los Cien Días.

16. `SAT_028_B070.json` · `9614`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B070:8338`): REVOLT

   Antes: REVOLT

   Ahora: REVOLUCION

17. `SAT_028_B070.json` · `9819`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B070:8543`): ENDS

   Antes: ENDS

   Ahora: TERMINO

18. `SAT_028_B070.json` · `9826`

   Contexto: Napoleón → Gillian; pregunta o reacción a la respuesta.

   Inglés de referencia (`B070:8550`): So close...

   Antes: Tan cerca...

   Ahora: Casi... Completa la frase.

19. `SAT_028_B070.json` · `9841`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B070:8565`): OVER

   Antes: OVER

   Ahora: TERMINADO

20. `SAT_028_B070.json` · `9998`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B070:8722`): REIN

   Antes: REIN

   Ahora: REINO

21. `SAT_028_B070.json` · `10005`

   Contexto: Napoleón → Gillian; pregunta o reacción a la respuesta.

   Inglés de referencia (`B070:8729`): Look it up in a dictionary.

   Antes: Busca en el diccionario.

   Ahora: No es el reino: es el tiempo que / estuvo en el trono.

22. `SAT_028_B070.json` · `10032`

   Contexto: Entrada de Gillian → comparador de contraseñas; dato interno.

   Inglés de referencia (`B070:8756`): REIGN

   Antes: REIGN

   Ahora: REINADO

23. `SAT_028_B070.json` · `10227`

   Contexto: Metal Gear → Gillian; ayuda para recordar la clave.

   Inglés de referencia (`B070:8949`): The Hundred Days' REIGN, remember?

   Antes: Los Cien Días del @REIGN@. La palabra es / REIGN. ¿Recuerdas?

   Ahora: El reinado de los Cien Días. Escribe / REINADO, Gillian.

24. `SAT_028_B070.json` · `10293`

   Contexto: Metal Gear → Gillian; ayuda para recordar la clave.

   Inglés de referencia (`B070:9015`): The revolution is OVER, remember?

   Antes: La revolución es OVER, ¿te acuerdas?

   Ahora: "La Revolución ha terminado". Escribe / TERMINADO, ¿recuerdas?

## Motor común de subtítulos: revisión tras los vídeos

Se mantiene **1.0-beta.5**. Esta revisión sustituye el método de dibujo de **los 2.064 subtítulos activados de los 32 bancos que los contienen**, incluida la introducción. No es una excepción para la explosión.

Los vídeos mostraron una limitación que las pruebas anteriores no habían detectado: el sistema anterior reutilizaba la ventana de diálogo, desplazaba retratos y ocultaba objetos para insertar cada tarjeta. Eso alteraba escenas diseñadas con sus propias posiciones y animaciones. Se elimina ese sistema.

- **Capa independiente:** texto blanco con contorno negro, centrado en la parte inferior de la imagen principal. Incluye el nombre del hablante cuando la tarjeta lo tiene. En la introducción se usa la parte inferior de la pantalla. Las ventanas originales tienen prioridad.
- **Animación y control:** no se escriben las celdas del diálogo, las posiciones, los ojos o las bocas de los retratos, las listas de objetos ni las banderas del mando. Los dos retratos y los movimientos especiales quedan a cargo del juego japonés. Los subtítulos no añaden esperas al guion.
- **Lectura:** una tarjeta puede mantenerse un mínimo de tiempo cuando hay un hueco, sin detener el juego. La siguiente tarjeta la sustituye inmediatamente; una ventana original o un cambio de banco la retiran. Se conservan los textos, los identificadores, las voces y todas las ventanas de audio `b0`/`b1` de esta beta.
- **Memoria y dibujo:** se compactan los glifos conservando sus píxeles. La fuente pasa de 69.552 a 62.608 bytes; el espacio liberado contiene la textura de subtítulos y su paleta, antes de las paletas originales. No se utilizan los gráficos de los marcos ni las imágenes de personajes. Se guardan y restauran las instrucciones de dibujo prestadas, porque el juego reutiliza algunos campos sin reescribirlos. El texto se prepara antes de la espera de refresco y se copia a vídeo al cambiar de tarjeta.
- **Layout global:** las 2.064 tarjetas, con sus nombres, caben en un máximo de tres líneas: 38 caracteres por línea en las escenas y 40 en la introducción. Se comprueban los límites de los 32 bancos y la fuente de las tildes, la ñ y los signos de apertura.

### Validación del motor nuevo

Las pruebas anteriores de esta página son históricas; por sí solas no demostraban fidelidad visual respecto al original japonés. Esta actualización añade comprobaciones específicas de esa fidelidad.

Pasan 60 pruebas y 4.595 comprobaciones parametrizadas. Se comparan píxel a píxel los 383 glifos originales que siguen referenciados y los 1.850 pares de la traducción. La imagen compilada verifica 22.361 textos sin errores de fuente. El comprobador de subtítulos usa ahora la geometría de la capa independiente; las reglas del antiguo planificador de ventanas quedan disponibles con `--legacy`. La comprobación de las ventanas de audio es conservadora: avisa de las frases rápidas aunque la tarjeta pueda aprovechar un hueco posterior para permanecer visible.

La imagen final arranca desde cero en Beetle Saturn y recorre 12.093 fotogramas: nueve tarjetas en la introducción, ocho pantallas de diálogo en el cuartel y seis menús, sin incidencias detectadas.

La comparación A/B usa la misma imagen, el mismo estado inicial y las mismas entradas de mando durante **7.523 fotogramas**, con la capa activada y desactivada. Incluye la salida de la fábrica, la explosión y el regreso al cuartel. Los cambios de banco coinciden y el reloj nativo termina con la misma cuenta: **no se observa retraso acumulado**. Hay tres muestras con un fotograma de diferencia transitoria; no se afirma identidad ciclo a ciclo. Se verifican además los mapas de píxeles de **23 tarjetas reproducidas**, byte a byte frente a su composición esperada.

La comparativa visual de 50 segundos contiene 500 parejas de capturas. Los retratos conservan sus posiciones y movimientos, y los marcos permanecen completos. Se observan diferencias puntuales de fase en ojos y bocas y en seis muestras de la imagen principal; no se presenta la prueba como una comparación íntegramente idéntica píxel a píxel. También se corrige un parpadeo del texto: el avance del audio llega por bloques y puede permanecer quieto hasta 18 fotogramas durante una frase; el antiguo umbral de ocho confundía esas pausas con su final. El margen pasa a 30 sin detener el juego.

El comprobador de la capa devuelve **cero errores de texto, fuente, anchura, orden y solapamiento**. Conserva **49 avisos de lectura rápida** calculados con las ventanas de audio estrictas y **dos avisos de estilo** por dos puntos. La permanencia visual puede aprovechar los huecos; las voces y las animaciones no se alargan para resolver esos avisos. Ambos xdelta reconstruyen las pistas compiladas byte a byte a partir del volcado japonés; la tercera pista permanece idéntica al original.

La cobertura estática abarca todos los subtítulos. La reproducción completa de todas las ramas del juego y las pruebas en una Saturn física siguen pendientes.

## Nota de Gibson, imágenes, subtítulos breves y arranque

Esta actualización mantiene **1.0-beta.5**. Añade **53 cambios de texto** (29 entradas de banco y 24 tarjetas de subtítulos), restaura la textura de las seis variantes de la nota y actualiza las pantallas de arranque.

- **Pista de Gibson:** las **19 lecturas o referencias** al mensaje se unifican como **«Busca en la casa»**. El imperativo pide buscar dentro de la casa, no encontrar una casa. Conserva la doble referencia posterior a la vivienda de Gibson y a la casa en miniatura. No se convierte el dibujo del disquete en un signo nuevo ni se altera la explicación del acertijo.
- **Aspecto del papel:** se sustituye el fondo aplanado por una textura de papel con pliegues, ajustada a la paleta original, en `361_note`–`366_note`. El texto sigue en tres líneas: «Busca / en la / casa». Se comprueba que el contorno y la zona del símbolo, desde x=40, permanecen idénticos al original. El original inglés de las seis imágenes es «Search / the / house».
- **Otras imágenes y sus lecturas:** se cotejan los rótulos, notas y páginas gráficas con sus menciones en el guion. Se unifica la nota de Harry como **«Face to Face»**, igual que la imagen; al leerla se explica «cara a cara». El juego de letras del letrero conserva **«Great Meals» → «Eat Me»** y se aclara «Cómeme», en lugar de inventar un letrero «Grandes Comidas» que no aparece en la imagen. Se mantienen `OLEEN` y `QUEEN`, necesarios para la pista del neón. Las páginas de Gibson mantienen su contenido y numeración; las explicaciones en diálogo pueden ser paráfrasis, sin alterar los términos de las pistas.
- **Suelo y agua:** «Pies» pasa a **«Suelo»** en la etiqueta de mirar/investigar de la fábrica. Se revisan las otras menciones: los pies y piernas de Metal, incluido el salto del triciclo, sí son partes del cuerpo. El inglés de la gotera dice **«sprinkler»**: se deja **«Gotea agua del rociador»**, referido al rociador contra incendios, no se lo cambia por una tubería.
- **Huida y regreso a recepción:** se reduce la secuencia de 19 tarjetas de la bomba de 492 a **404 caracteres** (18 % menos). El regreso, incluida la conversación con Mika y la entrada al despacho del jefe, pasa de 466 a **387 caracteres** en 11 tarjetas (17 % menos). Se conservan el sentido, los tiempos, los identificadores, las voces y los retratos. Dos tarjetas se reparten por frases completas para evitar palabras aisladas al final. Se recupera además «¿Un Snatcher?», que antes repetía por error «¡Vamos a ver!».
- **Arranque:** se elimina la presentación independiente «PEPA SOFT HOUSE» con la versión. El robot aparece directamente, con crédito a la base inglesa de pepa, **TraduSquare · Snatcher para Mega CD** como referencia para el castellano, y **github.com/crodriguezdominguez/snatcher-translated-es** como proyecto de esta adaptación. Se conserva el aviso de ayuda de IA. La animación queda en 640 fotogramas, sin los 180 de la pantalla eliminada.

### Comprobaciones de esta actualización

Fuente compilada: 1.850 pares y 22.361 textos comprobados, sin incidencias. Se verifican 12.352 cadenas visibles de 39 bancos, 2.064 tarjetas y 366 registros protegidos. No hay desbordamientos ni nuevos avisos de lectura rápida en las tarjetas modificadas. Las seis notas se reconstruyen con su paleta original y se comprueba que no cambian los píxeles del símbolo ni el exterior del área editada.

Las 54 pruebas del sistema de seguimiento de texto pasan. La herramienta de pruebas reconoce ahora las etiquetas de los menús en castellano, sin confundirlas con submenús. El arranque y la conversación inicial se prueban en Beetle Saturn: 12.106 fotogramas, 17 pantallas de texto y 6 menús, sin incidencias detectadas en ese recorrido. Las capturas confirman la ausencia de la tarjeta de versión y los créditos del robot sin solapamientos. También se reproduce la investigación de la fábrica, la nota, el combate, la huida, la explosión y el regreso al cuartel con Mika y el jefe: 48.045 fotogramas adicionales, 189 pantallas de texto en B020 y 12 en B080. Las capturas muestran la nota y su lectura coincidentes y la salida con los subtítulos breves. En el recorrido se registran 17 avisos de filas que llegan a la última celda y 1 aviso de espacio junto al cambio de color, que se conservan para seguimiento; la comprobación con la fuente real no encuentra desbordamientos. Se pulsa A tras el combate para continuar. No se prueban todas las ramas alternativas.

La prueba repetida sobre la imagen final, tras equilibrar los saltos de línea, recorre 9.715 fotogramas desde el combate hasta el regreso: 14 pantallas de texto en B020 y 12 en B080, 3 menús y ninguna incidencia detectada. Se confirma la salida de la explosión y toda la conversación breve de regreso con Mika y el jefe.

Ambos xdelta se aplican al volcado original y reconstruyen las pistas compiladas byte a byte. La partida completa sigue pendiente.

## Cómo leer el contexto

«Habla / emisor» procede del rótulo de personaje del guion de Saturn o del campo `speaker` de los subtítulos. Las fichas, menús, narraciones y textos sin voz se distinguen de los diálogos. Un texto puede reutilizarse en varias ramas.

El guion identifica al hablante, pero no codifica el destinatario: los vocativos y los turnos cercanos permiten inferirlo. Se indican las atribuciones inferidas y los casos sin confirmar; no deben tomarse como una comprobación visual de cada escena. En las fichas, la primera persona de un «Mensaje» corresponde a la persona descrita.

## Auditoría de omisiones frente al inglés

Se han aplicado **391 correcciones adicionales**: 326 entradas de banco y 65 grupos de subtítulos (66 tarjetas físicas). Incluyen omisiones de contenido, errores de contexto, concordancias y ajustes de redacción. Se mantiene **1.0-beta.5**.

El cotejo sistemático abarca las **14.314 unidades de texto** del corpus inglés/español: diálogos, terminal Gaudi, fichas, menús, subtítulos, nombres y textos gráficos. Las tarjetas de una misma frase se han agrupado antes de comparar; también se han consultado las entradas próximas. Se han revisado manualmente los candidatos señalados por las comprobaciones de frases, cifras y correspondencia de contenido. Es una revisión editorial asistida, no una garantía de ausencia absoluta de errores ni una partida completa.

Las 12 etiquetas gráficas añadidas sin un campo inglés equivalente se han comprobado por separado en las imágenes de comparación: cartel de reclutamiento, Nueva partida / Continuar / Opciones, Tarjeta de memoria, Archivo 1–4, Salir y Vacío. Los **366 registros protegidos** de claves, iniciales y acertijos se conservan.

### Omisiones y continuaciones entre entradas

- **`SAT_022_B010.json` · `21020`:** «Here are the rules» sí estaba omitido. Lo dice el jefe a Gillian. Ahora termina con «Estas son las normas». Las entradas `21105`–`21524` enumeran las normas y `21629` las cierra; ninguna sustituía esta presentación.
- **`SAT_022_B010.json` · `30637`:** se recupera la presentación de la galería de tiro. Que una entrada cercana mencione el entrenamiento no basta: corresponde a otra rama de conversación.
- **`SAT_024_B030.json` · `16232` / `16343`:** se recuperan la ligereza y la resistencia a los cambios de temperatura en la descripción del bláster.
- **`SAT_024_B030.json` · `31728` / `31837`:** se restaura el aumento de los Freemen y su relación con el mercado laboral; no eran dos enunciados independientes.
- **`SAT_024_B030.json` · `32411` / `32520`:** se recupera el bajo nivel de vida antes de la continuación sobre los barrios marginales.
- **`SAT_032_B0B0.json` · `9145` / `9236`:** la fecha de los Juegos de Moscú ya estaba en la continuación. Se elimina el añadido erróneo «el día de hoy» y se conserva la frase repartida entre ambas entradas.
- **`subs_INTRO.json` · `INTRO_news_16` / `INTRO_news_16b`:** reparto válido del mismo párrafo entre tarjetas. El español siguiente ya contiene la explicación del nombre Snatchers; no se duplica.
- En otras escenas se recuperan datos sobre parentesco, operaciones militares, científicos, estado médico, autodestrucción de restos y pistas de la investigación. Se corrigen también «me la he quitado» al quitarse una máscara y «¡Agáchate!» ante un peligro.

### Presentación y contexto

Se conservan los identificadores, tiempos, interlocutores y retratos de las tarjetas. Los textos se ajustan a las mismas ventanas con la fuente real de Saturn. Las atribuciones dudosas se señalan expresamente. «Ahora» indica el texto vigente, también en los registros de revisiones anteriores que han vuelto a corregirse.

Las comprobaciones de anchura cubren 12.352 cadenas visibles de 39 bancos y 2.064 tarjetas, sin desbordamientos. No se introducen nuevos avisos de lectura superior a 25 caracteres por segundo en las tarjetas modificadas. La comprobación completa en partida sigue pendiente.

### Verificación de la auditoría anterior

- Fuente compilada: 1.848 pares gráficos y 22.342 textos comprobados, sin incidencias.
- 51 pruebas del sistema de seguimiento de texto superadas.
- Prueba en Beetle Saturn: introducción y conversaciones iniciales, 18.892 fotogramas, 46 pantallas de texto y 11 menús, sin incidencias detectadas en ese recorrido. No recorre el resto de la aventura ni todas las ramas.
- Segunda prueba sobre la imagen final: 12.096 fotogramas, 17 pantallas de texto y 6 menús, sin incidencias detectadas en el arranque y la conversación de recepción.
- Ambos xdelta se aplican de nuevo a las pistas originales y el resultado se compara byte a byte con la imagen compilada.
- El comprobador estricto de partición de tarjetas conserva avisos anteriores de segmentación y ritmo; no se ha rehecho todo el guion para adaptarlo a su partición automática. No detecta fallos de ajuste, glifos, solapamiento, orden o identificadores duplicados. Las tarjetas modificadas no añaden avisos de lectura rápida.

## Revisión adicional de la traducción

Se corrigen **440 registros o grupos de subtítulos adicionales**, manteniendo la versión **1.0-beta.5**. Esta pasada compara el texto visible con el guion inglés de Saturn y consulta la referencia de Mega CD para expresiones y terminología. No cambia los tiempos de las escenas ni las claves de los acertijos.

1. **Género y nombres propios:** Gillian deja de estar «asignada» o «registrada»; Lisa aparece como «identificada» y «eliminada»; Lorraine conserva el tratamiento de «doctora». Se corrigen referencias de las fichas y se mantienen Seed, Metal, Light y Little John como nombres. A petición del usuario, el nombre se unifica como **Iván Rodríguez**, también en el rótulo del personaje.
2. **Acciones del juego:** «dibujar» el bláster pasa a «sacar el bláster». «Salvar», «ahorrar» y «salvamento», cuando se refieren a la partida, se unifican como «Guardar», «guardar la partida» y «guardado». La explicación cita la opción real del menú: «Guardar».
3. **Errores de contexto:** las «cerillas» de Outer Heaven dejan de ser «partidos»; «trip the sensors» se traduce como «activar los sensores»; «picking a lock» pasa a «forzar una cerradura». Se corrigen la «desembocadura» del río y el año del modelo Interceptor, que aparecía erróneamente como 1942.
4. **Castellano natural:** «Ven a pensar en ello» pasa a «Ahora que lo pienso»; «Déjelo a mí», a «Déjamelo a mí»; se revisan «Me has pillado», «hacer que me compense» y otras frases hechas. El juego infantil usa «piedra, papel o tijera».
5. **Coherencia:** se unifican «galería de tiro», «sala de agentes», «JUNKER Eye», «videoteléfono», «Lucifer Alfa» y «tren tubular». Los niveles del simulador usan una redacción coherente en sus dos apariciones.
6. **Fichas y fragmentos incompletos:** se recuperan datos omitidos en biografías y descripciones, se corrigen «Altura», «Longitud» y «Pecho», y se completan frases cortadas.
7. **Puntuación y presentación:** se corrigen interrogaciones, exclamaciones y concordancias. Se eliminan barras verticales que habían quedado en varios subtítulos de Iván.

Los textos se redistribuyen respetando el ancho de las ventanas y las mismas tarjetas de subtítulos. La comprobación de todo el texto y las pruebas de escenas concretas no sustituyen una partida completa.

## Cambios

1. **Runner → agente de campo.** «Corredor» era un calco del inglés en las referencias al personal de JUNKER. En el hospital se usa «pasillo».
2. **Little John.** Se elimina «pequeño John». El menú muestra «Chip de Little John». Se corrige la entrega del chip: Metal debe dárselo a Harry; Harry no forma parte del nombre del robot.
3. **Navegador.** Se eliminan las variantes «navegante» para los robots de apoyo.
4. **Videoteléfono.** Se unifican «Videophone», «videofón» y las referencias ambiguas a «números de vídeo». Las acciones se expresan como llamadas o videollamadas.
5. **Cedro de las nieves.** Se eliminan «Cedar de Nieve» y «cedro de nieve».
6. **Nanomáquinas.** Se corrigen grafías como «nanomachinas».
7. **Mascota-bolso / mascotas-bolso.** Se unifica el animal utilizado como bolso y mascota; se toma como referencia la terminología del parche de Mega CD.
8. **Tren tubular.** Se traduce «Tube Liner» en los diálogos para que coincida con los menús.
9. **Surf aéreo y alerones aéreos.** Se eliminan «aerosof», «aerosofismo», «aero-surf» y «aerofins».
10. **Perro cantor.** Se traduce «Humming Dog», siguiendo la referencia de Mega CD.
11. **Pegatina.** Sustituye a «autocolante»; se ajusta la concordancia al femenino.
12. **Insectores y JUNKER.** Se elimina el plural inglés «Insectors» y se unifica la sigla JUNKER.
13. **Snatcher.** Se corrigen usos erróneos de «Raptor», «Rapadores», «cazadores» y «cazarrecompensas» cuando el original designa a los Snatchers. Las menciones legítimas a cazarrecompensas se conservan.
14. **Retrato robot.** Se unifican «retrato compuesto», «foto compuesta», «composite» y otros calcos al hablar del retrato del sospechoso. Se ajustan los artículos y participios al masculino.
15. **Carné de JUNKER.** Se unifican las referencias a «ID» e «identificación» del agente.
16. **Cabina de tiro y aceite bronceador.** Se unifican sus variantes. Se conserva la distinción entre aceite bronceador y protector solar, importante para la investigación.
17. **Términos técnicos.** «Ramjet» pasa a «estatorreactor»; «NMR», a «RMN»; se corrigen «glicoesfingolípidos», «microscopio de efecto túnel» y «lanzallamas».
18. **Otros restos de inglés y calcos.** Se traducen «Bony», «Cheapskate», «Cheerio», «Meowing», «Thorns», «idler», «Janitor», «Bust», «arcade» y «JUEGO OVER», además de títulos ficticios y lemas aún sin traducir. Se reformulan varias frases para que suenen naturales.
19. **Pista «Face to Face».** Se unifican las menciones con la inscripción de la imagen para que el jugador pueda reconocerla. Se conservan los nombres propios, modelos, marcas y claves de los acertijos.

## Comprobaciones

Se verifican los anchos con la fuente real de Saturn, los controles de color, los registros protegidos y la conservación de los tiempos e identificadores de los subtítulos. Los cambios se distribuyen en las mismas tarjetas de las escenas. La comprobación de anchura cubre todo el texto; no equivale a una partida completa de principio a fin.

Referencias terminológicas: [estatorreactor, Real Academia de Ingeniería](https://diccionario.raing.es/es/lema/estatorreactor), [resonancia magnética nuclear, CSIC](https://www.iqac.csic.es/plataformas-tecnologicas/resonancia-magnetica-nuclear/).

## Registro completo

242 registros o grupos de subtítulos revisados en esta actualización. El registro recoge el texto visible efectivo; los borradores ingleses conservados como referencia no se muestran en el juego.

1. `SAT_022_B010.json` · `17495`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): As you know, there are very few JUNKERs.

   Antes: Como sabes, hay muy pocos Junkers.

   Ahora: Como sabes, hay muy pocos JUNKER.

2. `SAT_022_B010.json` · `21020`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   **Omisión confirmada y corregida:** «Here are the rules» no figuraba en el español anterior de esta entrada ni se había trasladado a otra. Las normas se enumeran en `21105`–`21524`; `21629` dice «Esas son las cinco reglas», como cierre, y no sustituye la introducción. Se ha recuperado «Estas son las normas». No se atribuye esta omisión al layout.

   Original (inglés): JUNKERs have special powers that ordinary police officers don't. Here are the rules.

   Antes: Los Junkers tienen poderes especiales que los policías ordinarios no tienen.

   Ahora: Los JUNKER tienen poderes especiales que los policías ordinarios no tienen. Estas son las normas.

3. `SAT_022_B010.json` · `22509`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): This is the Mechanic room. All the equipment for JUNKER Runners is made here.

   Antes: Este es el cuarto del mecánico. Todo el equipo para los JUNKER RUNNERS se fabrica aquí.

   Ahora: Este es el taller. Aquí se fabrica todo el equipo de los agentes de campo de JUNKER.

4. `SAT_022_B010.json` · `25269`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Navigators were designed as robots to help JUNKERs with their investigations.

   Antes: Los navegadores fueron diseñados como robots para ayudar a los JUNKERS con sus investigaciones.

   Ahora: Los navegadores fueron diseñados como robots para ayudar a los JUNKER con sus investigaciones.

5. `SAT_022_B010.json` · `25356`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): They can detect things, analyze evidence, record data, handle communications, even treat injured JUNKERs in the field.

   Antes: Pueden detectar cosas, analizar pruebas, grabar datos, manejar comunicaciones, incluso tratar a los JUNKERS heridos en el campo.

   Ahora: Pueden detectar cosas, analizar pruebas, grabar datos, manejar comunicaciones, incluso tratar a los JUNKER heridos en el campo.

6. `SAT_022_B010.json` · `25541`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): No weapons. A Navigator's job is to provide information during investigations.

   Antes: No tiene armas. El trabajo de un navegante es proporcionar información durante las investigaciones.

   Ahora: No tiene armas. El trabajo de un navegador es proporcionar información durante las investigaciones.

7. `SAT_022_B010.json` · `25903`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): He's got a built-in videophone.

   Antes: Tiene un videofón incorporado.

   Ahora: Tiene un videoteléfono incorporado.

8. `SAT_022_B010.json` · `25926`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Harry Benson (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B010.

   Original (inglés): A videophone?

   Antes: ¿Un videofón?

   Ahora: ¿Un videoteléfono?

9. `SAT_022_B010.json` · `25941`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): A telephone with video. Choose 'Use Metal Gear', then 'Videophone' to use it.

   Antes: Un teléfono con vídeo. Elige 'Usar Metal Gear', luego 'Videofón' para usarlo.

   Ahora: Un teléfono con vídeo. Elige 'Usar Metal Gear', luego 'Videoteléfono' para usarlo.

10. `SAT_022_B010.json` · `27589`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Three Runners have already been killed trying to find out, and another was left in a vegetative state.

   Antes: Tres Corredores ya han muerto tratando de averiguarlo, y otro quedó en un estado vegetativo.

   Ahora: Ya han muerto tres agentes de campo intentando averiguarlo. Otro quedó en estado vegetativo.

11. `SAT_022_B010.json` · `28398`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): So you've got it already. Your JUNKER ID?

   Antes: Así que ya lo tienes. ¿Tu identificación de JUNKER?

   Ahora: Así que ya lo tienes. ¿Tu carné de JUNKER?

12. `SAT_022_B010.json` · `29130`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Gaudi sends information here that the Runners are cleared to read.

   Antes: Gaudi envía información aquí que los Corredores pueden leer.

   Ahora: Gaudi envía aquí la información que los agentes de campo tienen autorización para consultar.

13. `SAT_022_B010.json` · `30637`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): This is the Shooting range. JUNKERs practice here to improve their aim.

   Antes: Los Junkers entrenan aquí para mejorar su tiro.

   Ahora: Esta es la galería de tiro. Los JUNKER entrenan aquí para mejorar su puntería.

14. `SAT_022_B010.json` · `30725`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B010.

   Original (inglés): Human-shaped targets line the shooting booth.

   Antes: Objetivos en forma de hombre rodean la cabina de disparos.

   Ahora: En la cabina de tiro hay una fila de blancos con silueta humana.

15. `SAT_022_B010.json` · `30778`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): It's more like an arcade than a shooting range, isn't it?

   Antes: Es más como un arcade que un campo de tiro, ¿verdad?

   Ahora: Es más como un salón recreativo que una galería de tiro, ¿verdad?

16. `SAT_022_B010.json` · `39879`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Insert your JUNKER ID and you can use Gaudi.

   Antes: Introduce tu ID JUNKER y podrás usar a Gaudi.

   Ahora: Introduce tu carné de JUNKER y podrás usar a Gaudi.

17. `SAT_022_B010.json` · `39995`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): That's your JUNKER ID. Keep it safe.

   Antes: Esa es tu identificación JUNKER.

   Ahora: Ese es tu carné de JUNKER. No lo pierdas.

18. `SAT_023_B020.json` · `13204`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): A Navigator wouldn't leave his Runner without a very good reason.

   Antes: Un navegador no dejaría a su Corredor sin una muy buena razón.

   Ahora: Un navegador no abandonaría a su agente de campo sin una buena razón.

19. `SAT_023_B020.json` · `14623`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B020.

   Original (inglés): That Navigator we saw earlier?

   Antes: ¿El Navegante que vimos antes?

   Ahora: ¿El navegador que vimos antes?

20. `SAT_023_B020.json` · `15311`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): The Blaster's been bent like taffy.

   Antes: El bláster se ha doblado como un taffy.

   Ahora: El bláster se ha doblado como si fuera de caramelo.

21. `SAT_023_B020.json` · `18158`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): The Snow Cedar effect is blocking the videophone.

   Antes: El efecto Cedar de Nieve está bloqueando el videoteléfono.

   Ahora: El efecto cedro de las nieves está bloqueando el videoteléfono.

22. `SAT_023_B020.json` · `18248`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): The concentration of Snow Cedar pollen must have risen since then.

   Antes: La concentración de polen de cedro de nieve debe haber aumentado desde entonces.

   Ahora: La concentración de polen de cedro de las nieves debe haber aumentado desde entonces.

23. `SAT_023_B020.json` · `18305`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): The Snatchers may be spreading Snow Cedar pollen.

   Antes: Los Snatchers pueden estar difundiendo polen de cedro de nieve.

   Ahora: Los Snatchers pueden estar difundiendo polen de cedro de las nieves.

24. `SAT_023_B020.json` · `19247`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Little John's memory

   Antes: Memoria de L. John

   Ahora: Chip de Little John

25. `SAT_024_B030.json` · `9358`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): JUNKER consists of a Chief, called the Head or Brain, a Mechanic, an Operator, field investigators called Runners,

   Antes: ＠緑JUNKER cuenta con un jefe, al que llaman Cabeza o Cerebro, un mecánico, un operador y agentes de campo llamados Runners,

   Ahora: JUNKER cuenta con un jefe, al que llaman Cabeza o Cerebro, un mecánico, un operador y agentes de campo,

26. `SAT_024_B030.json` · `9937`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): JUNK handles the follow-up work at scenes after the Runners finish.

   Antes: ＠緑JUNK se encarga del trabajo de seguimiento en las escenas después de que los Corredores terminen.

   Ahora: JUNK se encarga del trabajo posterior en los lugares donde han intervenido los agentes de campo.

27. `SAT_024_B030.json` · `11893`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): 3. Under Civil Code Article 18, Section 12, "Human Rights Protection in Snatcher Cases,"

   Antes: ＠緑3. De acuerdo con el artículo 18, sección 12, del Código Civil, "Protección de los derechos

   Ahora: 3. Según el art. 18.12 del Código Civil, "Protección de los derechos humanos ante Snatchers",

28. `SAT_024_B030.json` · `12810`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): JK card

   Antes: Tarjeta JK

   Ahora: Carné de JUNKER

29. `SAT_024_B030.json` · `12821`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B030.

   Original (inglés): JK Card

   Antes: ＠緑Tarjeta JK

   Ahora: Carné de JUNKER

30. `SAT_024_B030.json` · `13974`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Runners are frequently injured. The following two blood replacement methods help improve their chances of survival and reduce fatalities.

   Antes: ＠緑Los corredores se lesionan con frecuencia. Los siguientes dos métodos de reemplazo de sangre ayudan a mejorar sus posibilidades de supervivencia y a reducir las muertes.

   Ahora: Los agentes de campo sufren heridas a menudo. Estos dos métodos de transfusión mejoran su supervivencia y reducen las bajas.

31. `SAT_024_B030.json` · `14443`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): It is stored at minus 42 degrees Celsius, then thawed and transfused back into the Runner as needed.

   Antes: ＠緑Se almacena a menos 42 grados centígrados, luego se descongela y se transfunde de nuevo al corredor según sea necesario.

   Ahora: Se conserva a -42 grados Celsius. Cuando hace falta, se descongela y se transfunde al agente de campo.

32. `SAT_024_B030.json` · `17511`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): 7. Snatchers are believed to hide in areas where a special variety of cedar called Snow Cedar grows.

   Antes: ＠緑7. Se cree que los cazadores se esconden en las zonas donde crece una variedad especial de cedro llamada cedro de las nieves.

   Ahora: 7. Se cree que los Snatchers se esconden en las zonas donde crece una variedad especial de cedro llamada cedro de las nieves.

33. `SAT_024_B030.json` · `17948`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Witch hunts called "Bioroid Hunts" break out across the city.

   Antes: ＠緑Las cacerías de brujas llamadas "Bioroid Hunts" estallan por toda la ciudad.

   Ahora: Se desatan por toda la ciudad cacerías de brujas contra los bioroides.

34. `SAT_024_B030.json` · `18695`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): The reward for eliminating a Snatcher is determined by the circumstances.

   Antes: ＠緑La recompensa por eliminar a un Raptor está determinada por las circunstancias.

   Ahora: La recompensa por eliminar a un Snatcher está determinada por las circunstancias.

35. `SAT_024_B030.json` · `23659`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): The abandoned Tube Liner tunnels still remain beneath the city.

   Antes: ＠緑Los túneles abandonados de Tube Liner siguen bajo la ciudad.

   Ahora: Los túneles abandonados del tren tubular siguen bajo la ciudad.

36. `SAT_024_B030.json` · `23748`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Land ownership issues and ground conditions have left the former Tube Liner network untouched.

   Antes: ＠緑Los problemas de propiedad de la tierra y las condiciones del suelo han dejado intacta la antigua red de Tube Liner.

   Ahora: Los problemas de propiedad de la tierra y las condiciones del suelo han dejado intacta la antigua red del tren tubular.

37. `SAT_024_B030.json` · `26725`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): The project is proceeding under the slogans "Turn the Red Planet Green" and "Mars: A New Colony." Its first phase

   Antes: ＠緑El proyecto continúa bajo los lemas "Turn the Red Planet Green" y "Mars: A New Colony".

   Ahora: El proyecto continúa bajo los lemas "Hagamos verde el planeta rojo" y "Marte, una nueva colonia".

38. `SAT_024_B030.json` · `28747`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Pochette pet

   Antes: Mascota de bolsillo

   Ahora: Mascota-bolso

39. `SAT_024_B030.json` · `28764`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B030.

   Original (inglés): Purse Pets

   Antes: ＠緑Mascotas de bolsillo

   Ahora: Mascotas-bolso

40. `SAT_024_B030.json` · `28793`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Pets developed from modified marsupials that can also serve as purses.

   Antes: ＠緑Las mascotas se desarrollaron a partir de marsupiales modificados que también pueden servir como bolsas.

   Ahora: Las mascotas-bolso se crearon a partir de marsupiales modificados para servir de mascota y de bolso.

41. `SAT_024_B030.json` · `28852`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): The added usefulness of a pet that doubles as a bag made them a major hit in the 2040s.

   Antes: ＠緑La utilidad añadida de una mascota que funciona como bolsa hizo de ellas un gran éxito en la década de 2040.

   Ahora: Su doble utilidad como mascota y bolso las convirtió en un gran éxito en la década de 2040.

42. `SAT_024_B030.json` · `29048`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Several companies disputed the copyright to Purse Pets at the time.

   Antes: ＠緑Varias compañías disputaron los derechos de autor de Purse Pets en ese momento.

   Ahora: Varias compañías disputaron los derechos de autor de mascotas-bolso en ese momento.

43. `SAT_024_B030.json` · `32013`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Many live outside the city's information network or underground in the abandoned Tube Liner tunnels.

   Antes: ＠緑Muchos viven fuera de la red de información de la ciudad o bajo tierra en los túneles abandonados de Tube Liner.

   Ahora: Muchos viven fuera de la red de información de la ciudad o bajo tierra en los túneles abandonados del tren tubular.

44. `SAT_024_B030.json` · `34154`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B030.

   Original (inglés): Two people match the composite portrait.

   Antes: ＠緑Dos personas coinciden con el retrato compuesto.

   Ahora: Dos personas coinciden con el retrato robot.

45. `SAT_024_B030.json` · `34253`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B030.

   Original (inglés): Amateur aero surfer. Age: 27.

   Antes: ＠緑Amateur aero surfer. Edad: 27.

   Ahora: Aficionado al surf aéreo. Edad: 27.

46. `SAT_024_B030.json` · `34627`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B030.

   Original (inglés): Printing the composite portrait.

   Antes: ＠緑Imprimiendo el retrato compuesto.

   Ahora: Imprimiendo el retrato robot.

47. `SAT_024_B030.json` · `34672`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B030.

   Original (inglés): Gillian, the composite portrait has finished printing.

   Antes: Gillian, el retrato compuesto ha terminado de imprimir.

   Ahora: Gillian, ya está impreso el retrato robot.

48. `SAT_025_B040.json` · `10870`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Naoya Hatsumi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 98-7543.

   Antes: ＠緑Videophone: 98-7543.

   Ahora: Videoteléfono: 98-7543.

49. `SAT_025_B040.json` · `11154`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Atsushi Mizutani. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 44-3667.

   Antes: ＠緑Videophone: 44-3667.

   Ahora: Videoteléfono: 44-3667.

50. `SAT_025_B040.json` · `15061`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Saki Nijino' ▽. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: △×○−△△×

   Antes: ＠緑El videofón: ωωωω △×○−△△×

   Ahora: El videoteléfono: △×○−△△×

51. `SAT_025_B040.json` · `15187`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Kazuhisa Hashimoto. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Role: Janitor. Personality: Harmless.

   Antes: ＠緑Papel: Janitor. Personalidad: Inofensivo.

   Ahora: Papel: conserje. Personalidad: Inofensivo.

52. `SAT_025_B040.json` · `17809`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Harry Benson. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): After the war, he moved to NASA and worked on ramjet engine development.

   Antes: ＠緑Después de la guerra, se trasladó a la NASA y trabajó en el desarrollo de motores ramjet.

   Ahora: Después de la guerra, se trasladó a la NASA y trabajó en el desarrollo de estatorreactores.

53. `SAT_025_B040.json` · `20685`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Jean Jack Gibson. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): A forensic police officer since 2010. After a Snatcher killed his wife during the 2041 Bioroid Panic, he requested a transfer to JUNKER.

   Antes: ＠緑Un oficial de policía forense desde 2010. Después de que un Snatcher mató a su esposa durante el Panic Bioroid de 2041, solicitó una transferencia a JUNKER.

   Ahora: Un oficial de policía forense desde 2010. Después de que un Snatcher mató a su esposa durante el pánico a los bioroides de 2041, solicitó una transferencia a JUNKER.

54. `SAT_025_B040.json` · `21789`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Mr. Big. Real name unknown.. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Rose from a small southern gang to the top of the underworld by trafficking the hallucinogen Liquid Sky.

   Antes: ＠緑Rose de una pequeña pandilla del sur a la cima del inframundo traficando el alucinógeno Liquid Sky.

   Ahora: Pasó de una banda del sur a dominar el hampa gracias al tráfico del alucinógeno Liquid Sky.

55. `SAT_027_B060.json` · `9383`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B060.

   Original (inglés): What was Napoleon's videophone number?

   Antes: ¿Cuál era el número de video de Napoleón?

   Ahora: ¿Cuál era el número de videoteléfono de Napoleón?

56. `SAT_027_B060.json` · `20904`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Jamie Seed / Lorraine (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B060.

   Original (inglés): My JUNKER ID will get us through.

   Antes: Mi identificación JUNKER nos abrirá paso.

   Ahora: Mi carné de JUNKER nos abrirá paso.

57. `SAT_027_B060.json` · `21464`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: No determinado con seguridad; revisar la escena.

   Contexto: Texto del banco B060.

   Original (inglés): Want to go to the arcade at Harbor Land?

   Antes: ¿Quieres ir al arcade de Harbor Land?

   Ahora: ¿Quieres ir al salón recreativo de Harbor Land?

58. `SAT_027_B060.json` · `21947`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): Is that your JUNKER ID? It's surprisingly stylish.

   Antes: ¿Es tu ID de JUNKER? Está sorprendentemente bien elegido.

   Ahora: ¿Es tu carné de JUNKER? Está sorprendentemente bien elegido.

59. `SAT_028_B070.json` · `19618`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B070.

   Original (inglés): Thank you for inviting me to the arcade the other day.

   Antes: Gracias por invitarme al arcade el otro día.

   Ahora: Gracias por invitarme al salón recreativo el otro día.

60. `SAT_028_B070.json` · `20168`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B070.

   Original (inglés): Is that your JUNKER ID? It's surprisingly stylish.

   Antes: ¿Es tu ID de JUNKER? Es sorprendentemente elegante.

   Ahora: ¿Es tu carné de JUNKER? Es sorprendentemente elegante.

61. `SAT_029_B080.json` · `19245`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): That's the composite based on Isabella's description.

   Antes: Ese es el compuesto basado en la descripción de Isabella.

   Ahora: Ese es el retrato robot basado en la descripción de Isabella.

62. `SAT_029_B080.json` · `19715`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): About that composite,

   Antes: Sobre ese compuesto,

   Ahora: Sobre ese retrato robot,

63. `SAT_029_B080.json` · `23419`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): A videophone number or something.

   Antes: A ＠赤número de videofón＠白 o algo así.

   Ahora: Un número de videoteléfono o algo así.

64. `SAT_029_B080.json` · `26869`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Not even on the videophone?

   Antes: ¿Ni siquiera en el videofón?

   Ahora: ¿Ni siquiera en el videoteléfono?

65. `SAT_029_B080.json` · `26940`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): Come to think of it, (Jamie's videophone number is at my home.)

   Antes: Cuando lo pienso, (＠黄El número de videofón de Jamie está en mi casa.＠白)

   Ahora: Ahora que lo pienso, (el número de videoteléfono de Jamie está en mi casa.)

66. `SAT_029_B080.json` · `28515`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): It's the bottle with Napoleon's videophone number.

   Antes: Es la botella con el número de vídeo de Napoleón.

   Ahora: Es la botella con el número de videoteléfono de Napoleón.

67. `SAT_029_B080.json` · `33743`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): A composite? Why don't you check Gaudi?

   Antes: ¿Una composición? ¿Por qué no revisas a Gaudi?

   Ahora: ¿Un retrato robot? ¿Por qué no lo consultas en Gaudi?

68. `SAT_029_B080.json` · `34107`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Could it be a videophone number, as Mika suggested?

   Antes: ¿Podría ser un ＠赤número de videofón＠白, como sugirió Mika?

   Ahora: ¿Podría ser un número de videoteléfono, como sugirió Mika?

69. `SAT_029_B080.json` · `37109`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Those were only Insectors last time.

   Antes: La última vez solo eran Insectors.

   Ahora: La última vez solo eran insectores.

70. `SAT_029_B080.json` · `37779`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Interference from the shooting booths prevents videophone calls here.

   Antes: La interferencia de las cabinas de disparo impide las llamadas de video aquí.

   Ahora: La interferencia de las cabinas de tiro impide las videollamadas aquí.

71. `SAT_029_B080.json` · `37869`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Saving here will pick up noise from the shooting booths.

   Antes: Guardar aquí recogerá ruido de las cabinas de disparo.

   Ahora: Si guardas aquí, las cabinas de tiro provocarán interferencias.

72. `SAT_029_B080.json` · `40911`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): A composite based on a witness's description.

   Antes: Un compuesto basado en la descripción de un testigo.

   Ahora: Un retrato robot basado en la descripción de un testigo.

73. `SAT_029_B080.json` · `41749`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): A computer-generated 2D composite made by Gaudi.

   Antes: Un compuesto 2D generado por computadora hecho por Gaudi.

   Ahora: Un retrato robot en 2D generado por Gaudi.

74. `SAT_032_B0B0.json` · `8509`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): Jamie's videophone number is on the back. 39-3444.

   Antes: El número de vídeo de Jamie está en la parte de atrás. ＠赤39-3444＠白.

   Ahora: El número de videoteléfono de Jamie está en la parte de atrás. 39-3444.

75. `SAT_032_B0B0.json` · `8590`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): There are numbers on the back. 39-3444. A videophone number?

   Antes: Hay números en la parte de atrás. ＠赤39-3444＠白. ¿Un número de vídeo?

   Ahora: Hay números en la parte de atrás. 39-3444. ¿Un número de videoteléfono?

76. `SAT_032_B0B0.json` · `10373`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): If Jamie moves in, I could bear being your Navigator a little longer.

   Antes: Si Jamie se muda, podría soportar ser tu navegante un poco más.

   Ahora: Si Jamie se muda, podría soportar ser tu navegador un poco más.

77. `SAT_032_B0B0.json` · `14490`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): A composite based on a witness's description.

   Antes: Un compuesto basado en la descripción de un testigo.

   Ahora: Un retrato robot basado en la descripción de un testigo.

78. `SAT_032_B0B0.json` · `15326`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): A computer-generated 2D composite made by Gaudi.

   Antes: Un compuesto 2D generado por computadora hecho por Gaudi.

   Ahora: Un retrato robot en 2D generado por Gaudi.

79. `SAT_032_B0B0.json` · `16830`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): "Face to face." The note reveals the secret of the optical illusion.

   Antes: "Face to face". La nota revela el secreto de la ilusión óptica.

   Ahora: "Face to Face". La nota revela el secreto de la ilusión óptica.

80. `SAT_033_B0C0.json` · `11598`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): Show me your JUNKER ID again first.

   Antes: Primero muéstrame tu ID de JUNKER.

   Ahora: Primero muéstrame tu carné de JUNKER.

81. `SAT_033_B0C0.json` · `12741`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): She means your JUNKER ID.

   Antes: Se refiere a su ID JUNKER.

   Ahora: Se refiere a su carné de JUNKER.

82. `SAT_033_B0C0.json` · `14074`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): She knows JUNKERs can access Alphaville.

   Antes: Ella sabe que los Junkers pueden acceder a Alphaville.

   Ahora: Ella sabe que los JUNKER pueden acceder a Alphaville.

83. `SAT_033_B0C0.json` · `21639`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): Dogs hate Navigators. Please don't make me.

   Antes: Los perros odian a los navegantes. No me obligues.

   Ahora: Los perros odian a los navegadores. No me obligues.

84. `SAT_033_B0C0.json` · `21758`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): Ouch! Thorns?

   Antes: ¿Thorns?

   Ahora: ¡Ay! ¿Espinas?

85. `SAT_033_B0C0.json` · `27804`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): GAME OVER!!!!!

   Antes: ＠赤JUEGO OVER＠白!!!!!

   Ahora: ¡FIN DE LA PARTIDA!

86. `SAT_033_B0C0.json` · `30110`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): Ordinary sunscreen. The sticker has the logo of the shop that sold it.

   Antes: Protector solar normal. El autocolante tiene el logotipo de la tienda que lo vendió.

   Ahora: Protector solar normal. La pegatina tiene el logotipo de la tienda que lo vendió.

87. `SAT_033_B0C0.json` · `30323`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): A composite portrait based on a witness's description.

   Antes: Un retrato compuesto basado en la descripción de un testigo.

   Ahora: Un retrato robot basado en la descripción de un testigo.

88. `SAT_034_B0D0.json` · `12336`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Don't get angry. It's part of a Navigator's job.

   Antes: No te enfades, es parte del trabajo de un Navegante.

   Ahora: No te enfades, es parte del trabajo de un navegador.

89. `SAT_034_B0D0.json` · `12909`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): GAME OVER?

   Antes: ＠赤JUEGO OVER＠白?

   Ahora: ¿FIN DE LA PARTIDA?

90. `SAT_034_B0D0.json` · `18422`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Sunscreen? What does that mean?

   Antes: ¿Qué quiere decir eso?

   Ahora: ¿Protector solar? ¿Qué significa eso?

91. `SAT_034_B0D0.json` · `19226`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Show Napoleon your JUNKER ID.

   Antes: Muéstrale a Napoleón tu ID JUNKER.

   Ahora: Muéstrale a Napoleón tu carné de JUNKER.

92. `SAT_034_B0D0.json` · `19852`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Hold on. Show me your JUNKER ID first.

   Antes: Espera, primero muéstrame tu identificación de JUNKER.

   Ahora: Espera, primero muéstrame tu carné de JUNKER.

93. `SAT_034_B0D0.json` · `19905`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Show me your JUNKER ID.

   Antes: Muéstrame tu identificación de JUNKER.

   Ahora: Muéstrame tu carné de JUNKER.

94. `SAT_034_B0D0.json` · `19940`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Show me your JUNKER ID or I'm leaving!

   Antes: ¡Muéstrame tu identificación de JUNKER o me voy!

   Ahora: ¡Muéstrame tu carné de JUNKER o me voy!

95. `SAT_034_B0D0.json` · `20606`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Ordinary sunscreen. The sticker has the logo of the shop that sold it.

   Antes: Protector solar común. El autocolante tiene el logotipo de la tienda que lo vendió.

   Ahora: Protector solar común. La pegatina tiene el logotipo de la tienda que lo vendió.

96. `SAT_034_B0D0.json` · `20817`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): A composite portrait based on a witness's description.

   Antes: Un retrato compuesto basado en la descripción de un testigo.

   Ahora: Un retrato robot basado en la descripción de un testigo.

97. `SAT_034_B0D0.json` · `22675`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B0D0.

   Original (inglés): Don't keep checking your JUNKER ID, Gillian.

   Antes: No sigas comprobando tu identificación JUNKER, Gillian.

   Ahora: No sigas comprobando tu carné de JUNKER, Gillian.

98. `SAT_035_B0E0.json` · `8736`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0E0.

   Original (inglés): So that's why it's called Neo Kobe-yaki? Like Akashi dumplings made with pancake ingredients? Is it good?

   Antes: Así que por eso se llama Neo Kobe-yaki, como los dumplings de Akashi hechos con ingredientes de panqueque. ¿Está bueno?

   Ahora: Así que por eso se llama Neo Kobe-yaki, como las bolitas de masa de Akashi hechas con ingredientes de panqueque. ¿Está bueno?

99. `SAT_035_B0E0.json` · `13315`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Dependiente (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0E0.

   Original (inglés): Let's see. "Adult Video All-Stars"? "Pleasure Beyond Dimensions"?

   Antes: Veamos. ¿"Adult Video All-Stars"? ¿"Pleasure Beyond Dimensions"?

   Ahora: Veamos. ¿"Las estrellas del cine adulto"? ¿"Placer más allá de las dimensiones"?

100. `SAT_035_B0E0.json` · `19534`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Ordinary sunscreen. The sticker has the logo of the shop that sold it.

   Antes: El autocolante tiene el logotipo de la tienda que lo vendió.

   Ahora: Es un protector solar corriente. La pegatina lleva el logotipo de la tienda que lo vendió.

101. `SAT_035_B0E0.json` · `19751`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): A composite portrait based on a witness's description.

   Antes: Un retrato compuesto basado en la descripción de un testigo.

   Ahora: Un retrato robot basado en la descripción de un testigo.

102. `SAT_036_B0F0.json` · `13887`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): Ordinary sunscreen. The sticker has the logo of the shop that sold it.

   Antes: Protector solar normal. El autocolante tiene el logotipo de la tienda que lo vendió.

   Ahora: Protector solar normal. La pegatina tiene el logotipo de la tienda que lo vendió.

103. `SAT_036_B0F0.json` · `14100`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): A composite portrait based on a witness's description.

   Antes: Un retrato compuesto basado en la descripción de un testigo.

   Ahora: Un retrato robot basado en la descripción de un testigo.

104. `SAT_037_B100.json` · `19635`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Let's use this information to make a composite portrait on Gaudi back at headquarters and check it against the database.

   Antes: ＠黄Usemos esta información para hacer un retrato compuesto de Gaudi en la sede y comprobarlo en la base de datos.

   Ahora: Usemos estos datos para hacer un retrato robot con Gaudi en el cuartel y cotejarlo con la base de datos.

105. `SAT_037_B100.json` · `19728`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): So we're making a composite portrait?

   Antes: ¿Estamos haciendo un retrato compuesto?

   Ahora: ¿Estamos haciendo un retrato robot?

106. `SAT_037_B100.json` · `22246`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B100.

   Original (inglés): Remember these details, Gillian. We'll use them to make a composite portrait later.

   Antes: ＠黄Recuerda estos detalles, Gillian. Los usaremos para hacer un retrato compuesto más tarde.

   Ahora: Recuerda estos detalles, Gillian. Los usaremos para hacer un retrato robot más tarde.

107. `SAT_037_B100.json` · `22418`

   Habla / emisor: Isabella Velvet (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Bony, I'd say.

   Antes: Bony, yo diría.

   Ahora: Huesudo, diría yo.

108. `SAT_037_B100.json` · `23096`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B100.

   Original (inglés): All right, Metal. Let's ask her to come to headquarters. We'll make a composite on Gaudi.

   Antes: Muy bien, Metal, vamos a pedirle que venga al cuartel general, haremos un composite en Gaudi.

   Ahora: Muy bien, Metal. Pidámosle que venga al cuartel. Haremos un retrato robot con Gaudi.

109. `SAT_037_B100.json` · `24762`

   Habla / emisor: Isabella Velvet (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): I don't like JUNKERs.

   Antes: No me gustan los JUNKERs

   Ahora: No me gustan los JUNKER

110. `SAT_037_B100.json` · `25438`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): Well, they say women can be put off by good looks.

   Antes: Bueno, dicen que las mujeres pueden rechazar a los buenos-looking.

   Ahora: Bueno, dicen que las mujeres también rechazan a los hombres guapos.

111. `SAT_037_B100.json` · `32586`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): A composite portrait based on witness descriptions.

   Antes: Un retrato compuesto basado en descripciones de testigos.

   Ahora: Un retrato robot basado en descripciones de testigos.

112. `SAT_037_B100.json` · `33416`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): A 2D computer composite made by Gaudi.

   Antes: Un compuesto de computadoras 2D hecho por Gaudi.

   Ahora: Un retrato robot en 2D generado por Gaudi.

113. `SAT_038_B110.json` · `9637`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Why don't you show them the composite photo?

   Antes: ¿Por qué no les muestras la foto compuesta?

   Ahora: ¿Por qué no les muestras el retrato robot?

114. `SAT_038_B110.json` · `14926`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): This is no time to use the videophone.

   Antes: Este no es el momento de usar el videofón.

   Ahora: Este no es el momento de usar el videoteléfono.

115. `SAT_038_B110.json` · `15411`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): He looks just like the composite photo! But he's very tanned.

   Antes: Parece la foto compuesta, pero está muy bronceado.

   Ahora: Parece el retrato robot, pero está muy bronceado.

116. `SAT_038_B110.json` · `15819`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B110.

   Original (inglés): So he's an aero-surfer.

   Antes: Así que es un aero-surfer.

   Ahora: Así que practica surf aéreo.

117. `SAT_038_B110.json` · `16088`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): To be safe, I checked the functional glycosphingolipid macromolecules on his cell surfaces. There are no mutations.

   Antes: Para estar a salvo, comprobé las macromoléculas glicosphingolipid funcionales en sus superficies celulares. No hay mutaciones.

   Ahora: Para asegurarme, analicé las macromoléculas funcionales de glicoesfingolípidos de la superficie de sus células. No hay mutaciones.

118. `SAT_038_B110.json` · `18083`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): There's an aero-surfing board leaning against the wall.

   Antes: Hay una tabla de aerosofismo inclinada contra la pared.

   Ahora: Hay una tabla de surf aéreo inclinada contra la pared.

119. `SAT_038_B110.json` · `18333`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): It's tanning oil, which helps you tan, rather than sunscreen.

   Antes: Es aceite de bronceado, que te ayuda a broncearte, no a protegerte del sol.

   Ahora: Es aceite bronceador, que te ayuda a broncearte, no a protegerte del sol.

120. `SAT_038_B110.json` · `18464`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): It's an aero-surfing board, designed using the principles of aerodynamics.

   Antes: Es una tabla de aerosof, diseñada siguiendo los principios de la aerodinámica.

   Ahora: Es una tabla de surf aéreo, diseñada siguiendo los principios de la aerodinámica.

121. `SAT_038_B110.json` · `18730`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): There's an aero-surfing helmet, protective gear and aero-fins.

   Antes: Hay un casco de aero-surf, equipo de protección y aerofins.

   Ahora: Hay un casco de surf aéreo, protecciones y alerones aéreos.

122. `SAT_038_B110.json` · `19096`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): No, it isn't. It's tanning oil. It doesn't look as if it's been used recently.

   Antes: No, no lo es. Es＠赤 aceite de bronceado.＠白 No parece que lo hayan usado recientemente.

   Ahora: No, no lo es. Es aceite bronceador. No parece que lo hayan usado recientemente.

123. `SAT_038_B110.json` · `19187`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B110.

   Original (inglés): There's a world of difference between sunscreen and tanning oil!

   Antes: ¡Hay una gran diferencia entre el protector solar y el aceite de bronceado!

   Ahora: ¡Hay una gran diferencia entre el protector solar y el aceite bronceador!

124. `SAT_038_B110.json` · `19270`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): It's definitely ordinary tanning oil. The instructions on the bottle say so too.

   Antes: Es sin duda aceite de bronceado común. Las instrucciones de la botella lo dicen también.

   Ahora: Es sin duda aceite bronceador común. Las instrucciones de la botella lo dicen también.

125. `SAT_038_B110.json` · `20007`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Judging by your reaction, there's no Snow Cedar pollen here either.

   Antes: A juzgar por tu reacción, tampoco hay polen de Cedro de Nieve aquí.

   Ahora: A juzgar por tu reacción, tampoco hay polen de cedro de las nieves aquí.

126. `SAT_038_B110.json` · `20778`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): It's just sunscreen. The sticker has the logo of the store that sold it.

   Antes: Es solo un protector solar. El autocolante tiene el logotipo de la tienda que lo vendió.

   Ahora: Es solo un protector solar. La pegatina tiene el logotipo de la tienda que lo vendió.

127. `SAT_038_B110.json` · `20991`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): It's the composite photo we made from the witness's description.

   Antes: Es la foto compuesta que hicimos a partir de la descripción del testigo.

   Ahora: Es el retrato robot que hicimos a partir de la descripción del testigo.

128. `SAT_038_B110.json` · `21821`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): It's a two-dimensional composite photo generated by Gaudi.

   Antes: Es una foto compuesta bidimensional generada por Gaudi.

   Ahora: Es un retrato robot bidimensional generado por Gaudi.

129. `SAT_039_B120.json` · `7972`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): We're directly above the old Tube Liner subway route.

   Antes: Estamos justo por encima de la antigua ruta del metro Tube Liner.

   Ahora: Estamos justo encima del antiguo trazado del tren tubular.

130. `SAT_039_B120.json` · `10614`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): Let's use the videophone later.

   Antes: Usemos el videofón más tarde.

   Ahora: Usemos el videoteléfono más tarde.

131. `SAT_039_B120.json` · `12885`

   Habla / emisor: Lisa Nielsen (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): Freddy? Freddy, a Snatcher? That can't be.

   Antes: ¿Freddy, un cazarrecompensas?

   Ahora: ¿Freddy? ¿Un Snatcher? No puede ser.

132. `SAT_039_B120.json` · `12976`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Lisa Nielsen (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): This is a computer-generated composite of a suspect seen at the crime scene.

   Antes: Esta es una composición generada por computadora de un sospechoso visto en la escena del crimen.

   Ahora: Es un retrato robot de un sospechoso visto en el lugar del crimen, generado por ordenador.

133. `SAT_039_B120.json` · `13235`

   Habla / emisor: Lisa Nielsen (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): Now that you mention it, he's been acting strangely lately. But a Snatcher?

   Antes: Ahora que lo mencionas, ha estado actuando extrañamente últimamente. ¿Pero un cazarrecompensas?

   Ahora: Ahora que lo mencionas, ha estado actuando extrañamente últimamente. ¿Pero un Snatcher?

134. `SAT_039_B120.json` · `15760`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Lisa Nielsen (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): We have a composite photo.

   Antes: Tenemos una foto compuesta.

   Ahora: Tenemos un retrato robot.

135. `SAT_039_B120.json` · `15861`

   Habla / emisor: Lisa Nielsen (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): You can make any sort of composite photo these days, can't you?

   Antes: En estos tiempos se puede hacer cualquier tipo de foto compuesta, ¿no?

   Ahora: En estos tiempos se puede hacer cualquier tipo de retrato robot, ¿no?

136. `SAT_039_B120.json` · `15931`

   Habla / emisor: Lisa Nielsen (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): Could you show me that composite?

   Antes: ¿Podrías mostrarme esa foto compuesta?

   Ahora: ¿Podrías mostrarme ese retrato robot?

137. `SAT_039_B120.json` · `16567`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): Could it be Snow Cedar?

   Antes: ¿Podría ser Cedar de Nieve?

   Ahora: ¿Podría ser cedro de las nieves?

138. `SAT_039_B120.json` · `19325`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): It's just sunscreen. The sticker has the logo of the store that sold it.

   Antes: Es solo un protector solar. El autocolante tiene el logotipo de la tienda que lo vendió.

   Ahora: Es solo un protector solar. La pegatina tiene el logotipo de la tienda que lo vendió.

139. `SAT_039_B120.json` · `19545`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): It's the composite photo we made from the witness's description.

   Antes: Es la foto compuesta que hicimos a partir de la descripción del testigo.

   Ahora: Es el retrato robot que hicimos a partir de la descripción del testigo.

140. `SAT_039_B120.json` · `20269`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): It's a two-dimensional composite photo generated by Gaudi.

   Antes: Es una foto compuesta bidimensional generada por Gaudi.

   Ahora: Es un retrato robot bidimensional generado por Gaudi.

141. `SAT_042_B150.json` · `13628`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Benson Cunningham, jefe de JUNKER (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): It really makes me feel the responsibility of being a Runner.

   Antes: Realmente me hace sentir la responsabilidad de ser un Corredor.

   Ahora: Me hace ser consciente de la responsabilidad que conlleva ser agente de campo.

142. `SAT_042_B150.json` · `16145`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): First, have Harry play back Little John's memory.

   Antes: Primero, haz que Harry rejuegue la memoria de Little John.

   Ahora: Primero, pídele a Harry que reproduzca la memoria de Little John.

143. `SAT_042_B150.json` · `16218`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Little John's memory is our lead.

   Antes: La memoria del pequeño John es nuestra pista.

   Ahora: La memoria de Little John es nuestra pista.

144. `SAT_042_B150.json` · `19345`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): You're starting to look the part when you hold up that JUNKER ID.

   Antes: Ya empiezas a tener pinta de JUNKER cuando muestras esa identificación.

   Ahora: Ya empiezas a tener pinta de JUNKER cuando muestras ese carné.

145. `SAT_042_B150.json` · `25910`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): Does she know any contact numbers besides the videophone here?

   Antes: ¿Tiene algún número de contacto además del videofón?

   Ahora: ¿Tiene algún número de contacto además del videoteléfono?

146. `SAT_042_B150.json` · `31789`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Little John's memory is reliable.

   Antes: La memoria del pequeño John es fiable.

   Ahora: La memoria de Little John es fiable.

147. `SAT_042_B150.json` · `34514`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Seeing this, you have to admit Navigators are pretty capable.

   Antes: Viendo esto, tienes que admitir que los navegantes son bastante capaces.

   Ahora: Viendo esto, tienes que admitir que los navegadores son bastante capaces.

148. `SAT_042_B150.json` · `36619`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Practice so you don't get another game over.

   Antes: Practica para que no vuelvas a tener un game over.

   Ahora: Practica para que no vuelvas a perder la partida.

149. `SAT_042_B150.json` · `36950`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): The shooting booths are neatly lined up.

   Antes: Las cabinas de disparos están bien alineadas.

   Ahora: Las cabinas de tiro están bien alineadas.

150. `SAT_042_B150.json` · `37191`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): The shooting booths cause too much interference to use the videophone in this room.

   Antes: Las cabinas de disparos generan demasiada interferencia como para usar el videofón en esta habitación.

   Ahora: Las cabinas de tiro generan demasiada interferencia como para usar el videoteléfono en esta habitación.

151. `SAT_042_B150.json` · `37270`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Saving here would pick up interference from the shooting booths.

   Antes: Ahorrar aquí provocaría interferencias de las cabinas de tiro.

   Ahora: Si guardas aquí, las cabinas de tiro provocarán interferencias.

152. `SAT_042_B150.json` · `40437`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): "Face to face." The note reveals the secret of the optical illusion.

   Antes: "Face to face". La nota revela el secreto de la ilusión óptica.

   Ahora: "Face to Face". La nota revela el secreto de la ilusión óptica.

153. `SAT_042_B150.json` · `42483`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): How do you know they're civilians? They could be Snatchers.

   Antes: ¿Cómo sabes que son civiles? Podrían ser cazadores.

   Ahora: ¿Cómo sabes que son civiles? Podrían ser Snatchers.

154. `SAT_043_B160.json` · `6398`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B160.

   Original (inglés): It says "Face to Face."

   Antes: Dice＠赤 "De cara a cara"＠白.

   Ahora: Dice "Face to Face".

155. `SAT_043_B160.json` · `6455`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B160.

   Original (inglés): Face to face?

   Antes: ¿De cara a cara?

   Ahora: ¿"Face to Face"? ¿Cara a cara?

156. `SAT_043_B160.json` · `8600`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B160.

   Original (inglés): "Face to face." The note reveals the secret of the optical illusion.

   Antes: "Face to face". La nota revela el secreto de la ilusión óptica.

   Ahora: "Face to Face". La nota revela el secreto de la ilusión óptica.

157. `SAT_043_B160.json` · `8663`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B160.

   Original (inglés): "Face to face." It's Harry's handwriting, but what does it mean?

   Antes: "Face to face". Es la letra de Harry, pero ¿qué significa?

   Ahora: "Face to Face". Es la letra de Harry, pero ¿qué significa?

158. `SAT_044_B170.json` · `1855`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B170.

   Original (inglés): Gillian! Jamie is calling on the videophone. I'll put her through!

   Antes: ¡Gillian! Jamie está llamando al videofón. ¡Te la paso!

   Ahora: ¡Gillian! Jamie está llamando al videoteléfono. ¡Te la paso!

159. `SAT_045_B180.json` · `12815`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): Welcome to Namiko's Telephone Game Quiz! Answer every question correctly to win a fabulous prize.

   Antes: Bienvenido a Namiko's Telephone Game Quiz ¡Responde correctamente a cada pregunta para ganar un fabuloso premio!

   Ahora: Bienvenido al concurso telefónico de Namiko. Responde bien a cada pregunta para ganar un fabuloso premio.

160. `SAT_045_B180.json` · `13207`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): What was the name of the veteran runner who was going to be your colleague?

   Antes: ¿Cómo se llamaba el veterano corredor que iba a ser tu colega?

   Ahora: ¿Cómo se llamaba el agente de campo veterano que iba a ser tu compañero?

161. `SAT_045_B180.json` · `14069`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): Please hang up your videophone and call again.

   Antes: Por favor, cuelgue su videofón y llame de nuevo.

   Ahora: Por favor, cuelgue su videoteléfono y llame de nuevo.

162. `SAT_045_B180.json` · `14406`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): Designer Ando often goes to the arcade. How many times a week does he go?

   Antes: El diseñador Ando va a menudo al arcade. ¿Cuántas veces a la semana va?

   Ahora: El diseñador Ando va a menudo al salón recreativo. ¿Cuántas veces a la semana va?

163. `SAT_045_B180.json` · `15629`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): The videophone number is 0990-31919.

   Antes: El número de video es ＠赤0990-31919.＠白

   Ahora: El número de videoteléfono es 0990-31919.

164. `SAT_045_B180.json` · `18873`

   Habla / emisor: Fukui II (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Snow Cedar pollen advisories are also in effect for some areas. Please take care.

   Antes: Las alertas por polen de Cedar de Nieve también están activas en algunas zonas. Tome precauciones.

   Ahora: Las alertas por polen de cedro de las nieves también están activas en algunas zonas. Tome precauciones.

165. `SAT_045_B180.json` · `19710`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Voz / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): The arcade?

   Antes: ¿En el arcade?

   Ahora: ¿En el salón recreativo?

166. `SAT_045_B180.json` · `24060`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Meowing?

   Antes: ¿Meowing?

   Ahora: ¿Maullidos?

167. `SAT_045_B180.json` · `27988`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Nijino (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Funfair, January 4. Want to go?

   Antes: Funfair, 4 de enero. ¿Quieres ir?

   Ahora: Feria, 4 de enero. ¿Quieres ir?

168. `SAT_045_B180.json` · `33660`

   Habla / emisor: Ijuin (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Sadly I am not an idler like you. Now, if you'll excuse me.

   Antes: Por desgracia no soy un idler como tú ahora, si me disculpas.

   Ahora: Por desgracia, no soy un holgazán como tú. Ahora, si me disculpas...

169. `SAT_045_B180.json` · `36485`

   Habla / emisor: Tsunashima (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Well, try calling videophone number 66-2286 and see.

   Antes: Bueno, prueba a llamar al número de video ＠赤66-2286＠白 y ya verás.

   Ahora: Bueno, prueba a llamar al número de videoteléfono 66-2286 y ya verás.

170. `SAT_045_B180.json` · `38100`

   Habla / emisor: Contestador / Yamagishi (texto reutilizado por varios hablantes; depende de la rama).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Cheerio~

   Antes: Cheerio~

   Ahora: ¡Hasta luego!

171. `SAT_045_B180.json` · `38984`

   Habla / emisor: Yamagishi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): doggedly, doggedly, doggedly, doggedly, doggedly, doggedly, doggedly kept picking this one.

   Antes: doggedly, doggedly, doggedly, doggedly, doggedly, doggedly, Doggedly seguía escogiendo este.

   Ahora: Una y otra vez, una y otra vez... No has dejado de elegir esta opción.

172. `SAT_045_B180.json` · `39165`

   Habla / emisor: Yamagishi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): And so (lol), all 500,000 or so N I J I N O 10 folk nationwide, videophone Miss Nijino right now!!

   Antes: ¡Y así (lol), todos los 500.000 o más de los fans de N I J I N O 10 de todo el país, ¡videofonen ahora mismo a Miss Nijino!!

   Ahora: ¡Así que los más de 500.000 fans de N I J I N O 10 de todo el país ya podéis llamar a Miss Nijino por el videoteléfono!

173. `SAT_045_B180.json` · `39382`

   Habla / emisor: Yamagishi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): ...Tried videophoning the other girls too?

   Antes: ¿Intentaste también videofonar a las otras chicas?

   Ahora: ¿También has llamado a las otras chicas por el videoteléfono?

174. `SAT_046_B190.json` · `7363`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B190.

   Original (inglés): But a Snatcher could be hiding among them.

   Antes: Pero un Raptor podría estar escondido entre ellos.

   Ahora: Pero un Snatcher podría estar escondido entre ellos.

175. `SAT_046_B190.json` · `9957`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): Cheapskate. Just showing it off?

   Antes: Cheapskate. ¿Sólo mostrándolo?

   Ahora: Tacaño. ¿Solo vas a enseñármelo?

176. `SAT_046_B190.json` · `10500`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): Timing is everything when you offer money. Otherwise he'll just keep taking it.

   Antes: El timing es clave cuando le ofreces dinero; si no, seguirá tomando.

   Ahora: El momento en que le ofreces dinero es clave. Si no aciertas, seguirá pidiendo.

177. `SAT_046_B190.json` · `10801`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Napoleón (hombre) / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B190.

   Original (inglés): It blooms in midwinter and its pollen causes allergies. Snow Cedar?!

   Antes: Florece a mediados de invierno y su polen causa alergias. ¿Cedro de Nieve?

   Ahora: Florece a mediados de invierno y su polen causa alergias. ¿Cedro de las nieves?

178. `SAT_046_B190.json` · `10874`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): We always detect Snow Cedar when a Snatcher appears.

   Antes: Siempre detectamos Cedro de Nieve cuando aparece un Snatcher.

   Ahora: Siempre detectamos cedro de las nieves cuando aparece un Snatcher.

179. `SAT_047_B1A0.json` · `8429`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1A0.

   Original (inglés): Sharp? A Snatcher?

   Antes: ¿Un raptor?

   Ahora: ¿Afilado? ¿Un Snatcher?

180. `SAT_047_B1A0.json` · `17307`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Little John's memory

   Antes: Memoria de L. John

   Ahora: Chip de Little John

181. `SAT_047_B1A0.json` · `21117`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): "Face to face." The note reveals the secret of the optical illusion.

   Antes: "Face to face". La nota revela el secreto de la ilusión óptica.

   Ahora: "Face to Face". La nota revela el secreto de la ilusión óptica.

182. `SAT_047_B1A0.json` · `21180`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): "Face to face." It's Harry's handwriting, but what does it mean?

   Antes: "Face to face". Es la letra de Harry, pero ¿qué significa?

   Ahora: "Face to Face". Es la letra de Harry, pero ¿qué significa?

183. `SAT_048_B1B0.json` · `4875`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): Can the videophone wait?

   Antes: ¿Puede esperar el videofón?

   Ahora: ¿Puede esperar el videoteléfono?

184. `SAT_048_B1B0.json` · `6078`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): As expected of a Humming Dog, it's quiet.

   Antes: Como se esperaba de un Humming Dog, es silencioso.

   Ahora: Como buen perro cantor, no hace ningún ruido.

185. `SAT_048_B1B0.json` · `6130`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): A Purse Pet. These synthetic marsupials doubled as handbags and pets, and were hugely popular with women last year.

   Antes: A ＠黄Mascotas de Purse＠白 Estos marsupiales sintéticos sirvieron de bolso y mascota, y fueron muy populares entre las mujeres el año pasado.

   Ahora: Una mascota-bolso. Estos marsupiales sintéticos sirven de mascota y de bolso. El año pasado se pusieron de moda entre las mujeres.

186. `SAT_048_B1B0.json` · `6268`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): It seems to have an injury inside its pouch. That's common with Purse Pets.

   Antes: Parece que tiene una lesión dentro de su bolsa. Eso es común con las Mascotas de Purse.

   Ahora: Parece que tiene una herida en la bolsa. Es habitual en las mascotas-bolso.

187. `SAT_049_B1C0.json` · `6464`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1C0.

   Original (inglés): Snatchers! Damn it! How did they find this place?

   Antes: ¡Demonios! ¿Cómo encontraron este lugar?

   Ahora: ¡Snatchers! ¡Maldita sea! ¿Cómo han encontrado este sitio?

188. `SAT_049_B1C0.json` · `10820`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1C0.

   Original (inglés): "Face to face." The note reveals the secret of the optical illusion.

   Antes: "Face to face". La nota revela el secreto de la ilusión óptica.

   Ahora: "Face to Face". La nota revela el secreto de la ilusión óptica.

189. `SAT_049_B1C0.json` · `10883`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1C0.

   Original (inglés): "Face to face." It's Harry's handwriting, but what does it mean?

   Antes: "Face to face". Es la letra de Harry, pero ¿qué significa?

   Ahora: "Face to Face". Es la letra de Harry, pero ¿qué significa?

190. `SAT_050_B1D0.json` · `13718`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): "Face to face." The note reveals the secret of the optical illusion.

   Antes: "Face to face". La nota revela el secreto de la ilusión óptica.

   Ahora: "Face to Face". La nota revela el secreto de la ilusión óptica.

191. `SAT_051_B1E0.json` · `8885`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): This area seems to be above the abandoned Tube Liner subway.

   Antes: Este área parece estar por encima del abandonado metro de Tube Liner.

   Ahora: Esta zona parece estar sobre el antiguo trazado del tren tubular.

192. `SAT_051_B1E0.json` · `9921`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): We're in the hospital corridor.

   Antes: Estamos en el corredor del hospital.

   Ahora: Estamos en el pasillo del hospital.

193. `SAT_051_B1E0.json` · `10966`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): It's far too dirty to be a working hospital corridor.

   Antes: Es demasiado sucio para ser un corredor de hospital.

   Ahora: Es demasiado sucio para ser un pasillo de hospital.

194. `SAT_051_B1E0.json` · `12941`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): No traces of Snow Cedar either.

   Antes: Tampoco hay rastros de Cedar de Nieve.

   Ahora: Tampoco hay rastros de cedro de las nieves.

195. `SAT_051_B1E0.json` · `23542`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): "Face to face." The note reveals the secret of the optical illusion.

   Antes: "Face to face". La nota revela el secreto de la ilusión óptica.

   Ahora: "Face to Face". La nota revela el secreto de la ilusión óptica.

196. `SAT_051_B1E0.json` · `23605`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): "Face to face." It's Harry's handwriting, but what does it mean?

   Antes: "Face to face". Es la letra de Harry, pero ¿qué significa?

   Ahora: "Face to Face". Es la letra de Harry, pero ¿qué significa?

197. `SAT_053_B200.json` · `4925`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): We're in the hospital corridor.

   Antes: Estamos en el corredor del hospital.

   Ahora: Estamos en el pasillo del hospital.

198. `SAT_053_B200.json` · `12122`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): Nuclear magnetic resonance microscopes (NMR), scanning tunneling microscopes (STM), ultrahigh-voltage electron microscopes...

   Antes: Microscopios de resonancia magnética nuclear (NMR), microscopios de exploración de túneles (STM), microscopios electrónicos de ultraalta tensión...

   Ahora: Microscopios de resonancia magnética nuclear (RMN), microscopios de efecto túnel (STM), microscopios electrónicos de ultraalta tensión...

199. `SAT_053_B200.json` · `14980`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Randam Hajile (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B200.

   Original (inglés): Damn Snatchers. They didn't want the bodies identified.

   Antes: No querían identificar los cuerpos.

   Ahora: Malditos Snatchers. No querían que se identificaran los cadáveres.

200. `SAT_053_B200.json` · `15341`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): It probably connects to the underground ventilation system. It may reach the Tube Liner too.

   Antes: Probablemente se conecta con el sistema de ventilación subterránea. Tal vez llegue hasta el Tube Liner también.

   Ahora: Probablemente se conecta con el sistema de ventilación subterránea. Tal vez llegue hasta el tren tubular también.

201. `SAT_055_B220.json` · `11680`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): Even nanomachines will take time to treat that wound.

   Antes: Incluso las nanomachinas tardarán en tratar esa herida.

   Ahora: Incluso las nanomáquinas tardarán en tratar esa herida.

202. `SAT_055_B220.json` · `11733`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): I'll inject some nanomachines. Hold out your arm.

   Antes: Voy a inyectar algunas nanomachinas.

   Ahora: Voy a inyectarte nanomáquinas. Extiende el brazo.

203. `SAT_055_B220.json` · `12345`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B220.

   Original (inglés): Gillian? Could it be Snow Cedar?

   Antes: Gillian, ¿podría ser el Cedar de Nieve?

   Ahora: Gillian, ¿podría ser el cedro de las nieves?

204. `SAT_055_B220.json` · `12460`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): The scratches and the Snow Cedar confirm it.

   Antes: Los rasguños y el Cedar de Nieve lo confirman.

   Ahora: Los rasguños y el cedro de las nieves lo confirman.

205. `SAT_055_B220.json` · `14865`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B220.

   Original (inglés): Just as we suspected, Gillian. There's a low concentration of Snow Cedar.

   Antes: Como sospechábamos, Gillian. Hay una baja concentración de Cedro de Nieve.

   Ahora: Como sospechábamos, Gillian. Hay una baja concentración de cedro de las nieves.

206. `SAT_055_B220.json` · `14944`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B220.

   Original (inglés): Snow Cedar? Is it safe to breathe?

   Antes: ¿Cedro de Nieve? ¿Es seguro respirar?

   Ahora: ¿Cedro de las nieves? ¿Es seguro respirar?

207. `SAT_055_B220.json` · `20466`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B220.

   Original (inglés): Insectors are probably guarding the exit too, Gillian.

   Antes: Probablemente los Insectors también vigilen la salida, Gillian.

   Ahora: Probablemente los insectores también vigilen la salida, Gillian.

208. `SAT_055_B220.json` · `20720`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B220.

   Original (inglés): Some kind of switch. Were the Insectors guarding it?

   Antes: ¿Un tipo de interruptor? ¿Los Insectors lo protegían?

   Ahora: ¿Un tipo de interruptor? ¿Los insectores lo protegían?

209. `SAT_055_B220.json` · `24980`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B220.

   Original (inglés): If I had a flamethrower, I'd burn it all.

   Antes: Si tuviera un lanzalamas, lo quemaría todo.

   Ahora: Si tuviera un lanzallamas, lo quemaría todo.

210. `SAT_055_B220.json` · `28931`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): Those Insectors were probably guarding this place.

   Antes: Esos Insectors probablemente vigilaban este lugar.

   Ahora: Esos insectores probablemente vigilaban este lugar.

211. `SAT_055_B220.json` · `29429`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B220.

   Original (inglés): Very likely. How is your arm, Gillian? There are bound to be Insectors guarding it.

   Antes: Muy probable. ¿Cómo te va el brazo, Gillian? Seguro que hay Insectors vigilando.

   Ahora: Muy probable. ¿Cómo te va el brazo, Gillian? Seguro que hay insectores vigilando.

212. `SAT_057_B240.json` · `7053`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B240.

   Original (inglés): Snow Cedar is a cedar variant developed by the military. It only grows in certain areas.

   Antes: El cedro de nieve es una variante de cedro desarrollada por los militares. Sólo crece en ciertas zonas.

   Ahora: El cedro de las nieves es una variante de cedro desarrollada por los militares. Sólo crece en ciertas zonas.

213. `SAT_057_B240.json` · `7233`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B240.

   Original (inglés): The only confirmed Snow Cedar growth in the city is along the Ina River. It was removed elsewhere because it's dangerous.

   Antes: El único crecimiento confirmado de Cedro de Nieve en la ciudad es a lo largo del río Ina.

   Ahora: En la ciudad solo se ha confirmado la presencia de cedro de las nieves junto al río Ina. En las demás zonas se eliminó por su peligrosidad.

214. `SAT_058_B250.json` · `6602`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B250.

   Original (inglés): Gillian, the Snow Cedar level here is too high to save.

   Antes: Gillian, el nivel de Cedar de Nieve aquí es demasiado alto para salvar.

   Ahora: Gillian, hay demasiado polen de cedro de las nieves para guardar la partida.

215. `SAT_058_B250.json` · `6707`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): Snow Cedar level too high.

   Antes: El nivel de Cedar de Nieve es demasiado alto.

   Ahora: El nivel de cedro de las nieves es demasiado alto.

216. `SAT_058_B250.json` · `6864`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B250.

   Original (inglés): As expected, the videophone won't work here.

   Antes: Como era de esperar, el videofón no funcionará aquí.

   Ahora: Como era de esperar, el videoteléfono no funcionará aquí.

217. `SAT_058_B250.json` · `11946`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): The Snow Cedar pollen concentration is extremely high.

   Antes: La concentración de polen de Cedro de Nieve es extremadamente alta.

   Ahora: La concentración de polen de cedro de las nieves es extremadamente alta.

218. `SAT_058_B250.json` · `12172`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): The Snow Cedar pollen is too dense for the videophone to work.

   Antes: El polen de Cedar de Nieve es demasiado denso para que el videofón funcione.

   Ahora: El polen de cedro de las nieves es demasiado denso para que el videoteléfono funcione.

219. `subs_B020.json` · `B020_002b`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Snatchers or Insectors may be hiding nearby.

   Antes: Los Snatcher o los Insectors pueden estar escondidos cerca.

   Ahora: Los Snatcher o los insectores pueden estar escondidos cerca.

220. `subs_B020.json` · `B020_005`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Little John!

   Antes: ¡El pequeño John!

   Ahora: ¡Little John!

221. `subs_B020.json` · `B020_006`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Little John?

   Antes: ¿El pequeño John?

   Ahora: ¿Little John?

222. `subs_B020.json` · `B020_008`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): How's Little John's memory? If it's intact, take it out.

   Antes: ¿Cómo está la memoria de Little John? Si está intacta, sácalo.

   Ahora: ¿Está intacto el chip de memoria de Little John? Si lo está, sácalo.

223. `subs_B080.json` · `B080_1_09`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Metal, give Harry Little John's memory chip, the one we found at the scene.

   Antes: Metal, dale el chip de memoria de Harry Little John, el que encontramos en la escena.

   Ahora: Metal, dale a Harry el chip de memoria de Little John que encontramos allí.

224. `subs_B080.json` · `B080_1_10`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Harry Benson (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Understood. Here's Little John's memory, Harry.

   Antes: Entendido. Aquí está el recuerdo de Little John, Harry.

   Ahora: Entendido. Aquí tienes el chip de memoria de Little John, Harry.

225. `subs_B0C0.json` · `B0C0_f41_0bb`

   Habla / emisor: Jean Jack Gibson (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): where a special cedar called Snow Cedar grows.

   Antes: donde crece un cedro especial llamado Cedro de Nieve.

   Ahora: donde crece un cedro especial llamado cedro de las nieves.

226. `subs_B0C0.json` · `B0C0_f42_0`

   Habla / emisor: Jean Jack Gibson (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Snow Cedar is an allergen that causes sore throats, sneezing and more.

   Antes: Cedro de Nieve es un alérgeno que causa dolor de garganta, estornudos y más.

   Ahora: El polen del cedro de las nieves provoca alergia: dolor de garganta, estornudos y otros síntomas.

227. `subs_B0E0.json` · `B0E0_017`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Yes. The images are gone.

   Antes: Sí. Las imágenes se han ido.

   Ahora: Sí. Las imágenes se han borrado.

228. `subs_B0E0.json` · `B0E0_018`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Gone? Just my luck.

   Antes: Gone? Solo mi suerte.

   Ahora: ¿Se han borrado? Qué mala suerte.

229. `subs_B100.json` · `B100_002`

   Habla / emisor: Pandillero (Thug) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): What the hell? They're JUNKERs! JUNKERs? Get lost, cops! You don't belong here!

   Antes: ¿Qué diablos? ¡Son JUNKERs! ¡Lárguense, policías! ¡No pertenecen aquí!

   Ahora: ¿Qué demonios? ¡Son JUNKER! ¿JUNKER? ¡Largo, polis! ¡Aquí no pintáis nada!

230. `subs_B110.json` · `B110_f3_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Ivan was using tanning oil, not sunscreen, when he went aero-surfing.

   Antes: Ivan estaba usando aceite de bronceado, no protector solar, cuando iba a aerosof.

   Ahora: Iván estaba usando aceite bronceador, no protector solar, cuando practicaba surf aéreo.

231. `subs_B110.json` · `B110_f11_0c`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): the Human Rights Protection Ordinance on Snatchers, I will now scan Ivan.

   Antes: la Ordenanza de Protección de Derechos Humanos sobre Rapadores, ahora voy a escanear a Ivan.

   Ahora: la Ordenanza de Protección de Derechos Humanos ante los Snatchers, ahora voy a escanear a Iván.

232. `subs_B110.json` · `B110_f17_0`

   Habla / emisor: Iván Rodríguez (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Hey! Help me! What did I do? I just love aero-surfing!

   Antes: ¡Ayuda! ¿Qué he hecho? ¡Me encanta el aero-surf!

   Ahora: ¡Ayuda! ¿Qué he hecho? ¡Me encanta el surf aéreo!

233. `subs_B140.json` · `B140_f3_00b`

   Habla / emisor: Narración o voz sin identificar en los metadatos.

   Se dirige a: Jugador o audiencia; sin destinatario individual confirmado.

   Contexto: Subtítulo; se han unido sus tarjetas para leer la frase completa.

   Original (inglés): to make a composite of the man Gibson had been following.

   Antes: para hacer una composición del hombre que Gibson había estado siguiendo.

   Ahora: para hacer un retrato robot del hombre que Gibson había estado siguiendo.

234. `subs_B140.json` · `B140_f3_00c`

   Habla / emisor: Narración o voz sin identificar en los metadatos.

   Se dirige a: Jugador o audiencia; sin destinatario individual confirmado.

   Contexto: Subtítulo; se han unido sus tarjetas para leer la frase completa.

   Original (inglés): HQ's main computer, Gaudi, checked the composite.

   Antes: La computadora principal de la sede, Gaudi, comprobó el compuesto.

   Ahora: La computadora principal de la sede, Gaudi, comprobó el retrato robot.

235. `subs_B140.json` · `B140_f3_16b`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Navigators record everything they do with their JUNKER,

   Antes: Los navegantes registran todo lo que hacen con su JUNKER,

   Ahora: Los navegadores registran todo lo que hacen con su JUNKER,

236. `subs_B1B0.json` · `B1B0_f8_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Snatchers hate dogs. This can't be their maintenance hospital.

   Antes: Los cazadores odian a los perros. Esto no puede ser su hospital de mantenimiento.

   Ahora: Los Snatchers odian a los perros. Esto no puede ser su hospital de mantenimiento.

237. `subs_B1D0.json` · `B1D0_f5_0`

   Habla / emisor: Napoleón (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): But my sneezing is caused by Snow Cedar pollen.

   Antes: Pero mi estornudo lo provoca el polen de cedro de nieve.

   Ahora: Pero mi estornudo lo provoca el polen de cedro de las nieves.

238. `subs_B210.json` · `B200_c_01`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Chin Shu Ho (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It's them! Snatchers! Get them!

   Antes: ¡Son ellos, los cazarrecompensas!

   Ahora: ¡Son ellos! ¡Snatchers! ¡A por ellos!

239. `subs_B220.json` · `B220_f68_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It's a Tube Liner tunnel!

   Antes: ¡Es un túnel Tube Liner!

   Ahora: ¡Es un túnel del tren tubular!

240. `subs_B240.json` · `B240_c9f54`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Mika Slayton (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Wait. What about that pollen? Snow Cedar!

   Antes: Espera, ¿qué pasa con ese polen? ¡Cedro de nieve!

   Ahora: Espera, ¿qué pasa con ese polen? ¡Cedro de las nieves!

241. `subs_B240.json` · `B240_c9f60`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): The blue areas show where Snow Cedar grows.

   Antes: Las áreas azules muestran dónde crece el cedro de nieve.

   Ahora: Las áreas azules muestran dónde crece el cedro de las nieves.

242. `subs_B260.json` · `B260_f50_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Little John? I understand!

   Antes: ¿El pequeño John? ¡Entiendo!

   Ahora: ¿Little John? ¡Entiendo!


## Registro completo de la revisión adicional

1. `SAT_021_B000.json` · `8559`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B000.

   Original (inglés): In the Saturn's Memory Manager screen, erase other data or copy it to the cartridge RAM and then restart the game.

   Antes: En la pantalla del administrador de memoria de Saturno, borra otros datos o copia a la memoria RAM del cartucho y luego reinicia el juego.

   Ahora: En la pantalla del administrador de memoria de Saturn, borra otros datos o copia a la memoria RAM del cartucho y luego reinicia el juego.

2. `SAT_021_B000.json` · `9612`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B000.

   Original (inglés): In the Saturn's Memory Manager, please erase all data in the backup RAM.

   Antes: En el administrador de memoria de Saturno, borra todos los datos de la memoria RAM de respaldo.

   Ahora: En el administrador de memoria de Saturn, borra todos los datos de la memoria RAM de respaldo.

3. `SAT_021_B000.json` · `9699`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B000.

   Original (inglés): No save data was found

   Antes: No se encontraron datos de almacenamiento

   Ahora: No hay partidas guardadas.

4. `SAT_021_B000.json` · `9769`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B000.

   Original (inglés): Please erase this data in the Saturn's Memory Manager.

   Antes: Por favor, borra estos datos en el administrador de memoria de Saturno.

   Ahora: Por favor, borra estos datos en el administrador de memoria de Saturn.

5. `SAT_021_B000.json` · `10690`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Ivan case

   Antes: El caso de Ivan

   Ahora: El caso de Iván

6. `SAT_021_B000.json` · `10701`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): At Ivan home

   Antes: En casa de Ivan

   Ahora: En casa de Iván

7. `SAT_021_B000.json` · `10714`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Ivan's door

   Antes: Puerta de Ivan

   Ahora: Puerta de Iván

8. `SAT_021_B000.json` · `10876`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): GoIn

   Antes: ¡Entrar

   Ahora: Entrar

9. `SAT_021_B000.json` · `11198`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Pre-Light

   Antes: Antes de la luz

   Ahora: Antes de Light

10. `SAT_021_B000.json` · `11666`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Snatch proc

   Antes: ¿Proceso Snatcher

   Ahora: Proceso Snatcher

11. `SAT_021_B000.json` · `11990`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): What of summit

   Antes: ¿Sobre la cumbre

   Ahora: Sobre la cumbre

12. `SAT_021_B000.json` · `12071`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Ivan

   Antes: Ivan

   Ahora: Iván

13. `SAT_022_B010.json` · `12177`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Recepcionista (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B010.

   Original (inglés): No luck. The shield's in the way.

   Antes: Sin suerte, el escudo está en medio.

   Ahora: No hay manera. El escudo estorba.

14. `SAT_022_B010.json` · `17152`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Above all, remember rule (2)! Break it and you'll lose your JUNKER authority.

   Antes: Sobre todo, recuerda la regla (2): rompela y perderás tu autoridad JUNKER.

   Ahora: Sobre todo, recuerda la norma (2). Si la incumples, perderás tus atribuciones como JUNKER.

15. `SAT_022_B010.json` · `19328`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): It proves you're a JUNKER. Take good care of it.

   Antes: Demuestra que eres un JUNKER. Tómate mucho cuidado con él.

   Ahora: Acredita que eres un JUNKER. Cuídalo bien.

16. `SAT_022_B010.json` · `19631`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Seed, that card is special. Be very careful with it.

   Antes: Semilla, esa tarjeta es especial. Sé muy cuidadoso con ella.

   Ahora: Seed, ese carné es especial. Ten mucho cuidado con él.

17. `SAT_022_B010.json` · `19817`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Seed, why do you keep looking around?

   Antes: Semilla, ¿por qué sigues mirando a tu alrededor?

   Ahora: Seed, ¿por qué no dejas de mirar a tu alrededor?

18. `SAT_022_B010.json` · `24526`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Please pick me up and run.

   Antes: Por favor, póngame y corre.

   Ahora: Cógeme en brazos y corre.

19. `SAT_022_B010.json` · `24551`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Harry Benson (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B010.

   Original (inglés): Are you serious? Just my luck.

   Antes: ¿Estás hablando en serio? ¡Solo mi suerte!

   Ahora: ¿En serio? Lo que me faltaba.

20. `SAT_022_B010.json` · `25638`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): He does have a save function. Choose 'Use Metal Gear', then 'Save' to save your investigation progress.

   Antes: Tiene una función de salvamento. Elige 'Usar Metal Gear', luego 'Salvar' para guardar el progreso de tu investigación.

   Ahora: También puede guardar la partida. Elige 'Usar Metal Gear' y después 'Guardar' para guardar tus avances.

21. `SAT_022_B010.json` · `26380`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Use the Junker Eye in the Shooting range to practice.

   Antes: Utiliza el ojo de JUNKER en el campo de tiro para practicar.

   Ahora: Usa el simulador JUNKER Eye de la galería de tiro para practicar.

22. `SAT_022_B010.json` · `26433`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): That's the booth you saw in the Shooting range earlier.

   Antes: Esa es la cabina que viste en el campo de tiro antes.

   Ahora: Es la cabina que viste antes en la galería de tiro.

23. `SAT_022_B010.json` · `26722`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B010.

   Original (inglés): That's right, Gillian. You didn't draw it in the Shooting range.

   Antes: Así es, Gillian, no lo dibujaste en el campo de tiro.

   Ahora: Así es, Gillian. En la galería de tiro no llegaste a sacar el bláster.

24. `SAT_022_B010.json` · `29041`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): This is the Squad room. What would you like to do?

   Antes: Esta es la sala de escuadrones. ¿Qué te gustaría hacer?

   Ahora: Esta es la sala de agentes. ¿Qué te gustaría hacer?

25. `SAT_022_B010.json` · `30089`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): expert systems and intelligent robotics. It's the most advanced AI system available.

   Antes: sistemas expertos y robótica inteligente. Es el sistema AI más avanzado disponible.

   Ahora: sistemas expertos y robótica inteligente. Es el sistema IA más avanzado disponible.

26. `SAT_022_B010.json` · `30712`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): This is the Shooting range.

   Antes: Este es el campo de tiro.

   Ahora: Esta es la galería de tiro.

27. `SAT_022_B010.json` · `30778`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): It's more like an arcade than a shooting range, isn't it?

   Antes: Es más como un salón recreativo que un campo de tiro, ¿verdad?

   Ahora: Es más como un salón recreativo que una galería de tiro, ¿verdad?

28. `SAT_022_B010.json` · `31070`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): On the controller, press START to draw and Ａ or Ｃ to fire.

   Antes: En el controlador, presiona START para dibujar y Ａ o Ｃ para disparar.

   Ahora: Pulsa START en el mando para sacar el bláster y Ａ o Ｃ para disparar.

29. `SAT_022_B010.json` · `31321`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): You'll be out in the field soon, so you'd better get some practice.

   Antes: Estarás pronto en el campo, así que será mejor que te pongas al día.

   Ahora: Pronto saldrás de misión. Más te vale practicar.

30. `SAT_022_B010.json` · `33908`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): I'd like to go easy on you, but I can't overlook you shooting civilians.

   Antes: Me gustaría ser suave contigo, pero no puedo pasar por alto que disparas a civiles.

   Ahora: Me gustaría ser indulgente contigo, pero no puedo pasar por alto que dispares a civiles.

31. `SAT_022_B010.json` · `34427`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Your aim doesn't seem bad. Work on your judgment first.

   Antes: Su puntería no parece mala. Primero trabaje en su juicio.

   Ahora: No tienes mala puntería. Primero aprende a distinguir los blancos.

32. `SAT_022_B010.json` · `35646`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B010.

   Original (inglés): (I can't see her belly button with that folder in the way.)

   Antes: (No puedo ver su ombligo con esa carpeta en el camino.)

   Ahora: (Con esa carpeta en medio no puedo verle el ombligo.)

33. `SAT_022_B010.json` · `36516`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Talk to him if you get stuck on a case. He'll know what you should do.

   Antes: Habla con él si te quedas atascado en un caso.

   Ahora: Si te atascas con un caso, habla con él. Sabrá orientarte.

34. `SAT_022_B010.json` · `37749`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): He seems to be out on a case. I'll introduce you when he gets back, but you might not see him today.

   Antes: Te lo presentaré cuando vuelva, pero tal vez no lo veas hoy.

   Ahora: Parece que está investigando un caso. Te lo presentaré cuando vuelva, aunque quizá hoy no llegues a verlo.

35. `SAT_022_B010.json` · `38245`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): You're not going to believe this. Jean's daughter is the Catherine Gibson!

   Antes: ¡No vas a creerlo! La hija de Jean es la Catherine Gibson!

   Ahora: ¡No te lo vas a creer! ¡La hija de Jean es la mismísima Catherine Gibson!

36. `SAT_022_B010.json` · `38323`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): You don't know her? She's the most popular model around. She's in commercials all the time!

   Antes: ¿No la conoces? ¡Es la modelo más popular de la zona. ¡Está en anuncios todo el tiempo!

   Ahora: ¿No la conoces? ¡Es la modelo más famosa de la zona! Sale en anuncios a todas horas.

37. `SAT_022_B010.json` · `40274`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B010.

   Original (inglés): It's a brand-new '42 Interceptor, tuned specifically for you, Gillian.

   Antes: Es un nuevo interceptor de 1942, ajustado específicamente para ti, Gillian.

   Ahora: Es un Interceptor del 42 a estrenar, ajustado especialmente para ti, Gillian.

38. `SAT_022_B010.json` · `40932`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

39. `SAT_023_B020.json` · `9419`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

40. `SAT_023_B020.json` · `11014`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B020.

   Original (inglés): I know. I've practiced in the Shooting range.

   Antes: Lo sé, he practicado en el campo de tiro.

   Ahora: Lo sé, he practicado en la galería de tiro.

41. `SAT_023_B020.json` · `12432`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): Anything could happen. Save frequently from now on.

   Antes: Cualquier cosa puede pasar, guarda partidas con frecuencia a partir de ahora.

   Ahora: Puede pasar cualquier cosa. A partir de ahora, guarda a menudo.

42. `SAT_023_B020.json` · `12519`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B020.

   Original (inglés): Come to think of it, I haven't saved once since we got to the factory ruins.

   Antes: Si lo pienso, no he guardado ni una sola vez desde que llegamos a las ruinas de la fábrica.

   Ahora: Ahora que lo pienso, no he guardado desde que llegamos a las ruinas de la fábrica.

43. `SAT_023_B020.json` · `13153`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B020.

   Original (inglés): With Gibson dead, that memory is all we have to go on.

   Antes: Con Gibson muerto, esa memoria es todo lo que tenemos que seguir.

   Ahora: Ahora que Gibson ha muerto, esa memoria es nuestra única pista.

44. `SAT_023_B020.json` · `18389`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): This ID card certifies all your authority as a JUNKER. Take good care of it.

   Antes: Esta tarjeta de identidad certifica toda su autoridad como JUNKER.

   Ahora: Este carné acredita tus atribuciones como JUNKER. Cuídalo bien.

45. `SAT_023_B020.json` · `19873`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B020.

   Original (inglés): Metal?!

   Antes: ¿El metal?

   Ahora: ¿Metal?

46. `SAT_023_B020.json` · `20116`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B020.

   Original (inglés): Metal?

   Antes: ¿El metal?

   Ahora: ¿Metal?

47. `SAT_023_B020.json` · `20376`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B020.

   Original (inglés): I get caught up in the investigation.

   Antes: Me metí en la investigación.

   Ahora: Me absorbe tanto la investigación que se me olvida.

48. `SAT_024_B030.json` · `5939`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B030.

   Original (inglés): 'The Catastrophe'

   Antes:  "La Catástrofe

   Ahora: "La Catástrofe"

49. `SAT_024_B030.json` · `6041`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Lucifer Alpha, a biological weapon under development by the former Soviet military, escaped into the atmosphere, causing history's worst biological disaster.

   Antes: Lucifer Alpha, un arma biológica en desarrollo por el ex ejército soviético, escapó a la atmósfera, causando el peor desastre biológico de la historia.

   Ahora: Lucifer Alfa, un arma biológica en desarrollo por el ex ejército soviético, escapó a la atmósfera, causando el peor desastre biológico de la historia.

50. `SAT_024_B030.json` · `6229`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Six months later, Lucifer Alpha was approaching Asia when it mutated and became harmless.

   Antes: Seis meses después, Lucifer Alpha se acercaba a Asia cuando mutó y se volvió inofensivo.

   Ahora: Seis meses después, Lucifer Alfa se acercaba a Asia cuando mutó y se volvió inofensivo.

51. `SAT_024_B030.json` · `7128`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): The lingering effects of Lucifer Alpha will prevent any plants or animals from growing there for the next half century.

   Antes: Los efectos persistentes de Lucifer Alpha impedirán que las plantas o animales crezcan allí durante el próximo medio siglo.

   Ahora: Los efectos persistentes de Lucifer Alfa impedirán que las plantas o animales crezcan allí durante el próximo medio siglo.

52. `SAT_024_B030.json` · `11209`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Squad room.Computer room, housing the Gaudi AI. Tricycle parking area.

   Antes: Sala de escuadrones.Sala de computadoras, alojamiento de la IA Gaudi.

   Ahora: Sala de agentes. Sala informática, donde se aloja la IA Gaudi. Aparcamiento de triciclos.

53. `SAT_024_B030.json` · `11547`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Videophone: 256-128. Snatcher emergency hotline.

   Antes: Videofono: 256-128. Línea de emergencia de Snatcher.

   Ahora: Videoteléfono: 256-128. Línea de emergencia de Snatcher.

54. `SAT_024_B030.json` · `13214`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Together, these fibers provide heat resistance and durability. Flex Armor hardens under pressure or impact

   Antes: Juntas, estas fibras proporcionan resistencia al calor y durabilidad.

   Ahora: Estas fibras resisten el calor y el desgaste. La armadura flexible se endurece al recibir presión o impactos

55. `SAT_024_B030.json` · `13843`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): It allows oxygen exchange but blocks perspiration and waste removal, so it must be peeled off within 24 hours.

   Antes: Permite el intercambio de oxígeno pero bloquea la sudoración y la eliminación de desechos, por lo que debe ser retirado dentro de las 24 horas.

   Ahora: Permite el intercambio de oxígeno, pero impide sudar y eliminar residuos. Debe retirarse antes de 24 horas.

56. `SAT_024_B030.json` · `16175`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): The only officially approved firearm capable of destroying Snatchers.

   Antes: El único arma de fuego oficialmente aprobada capaz de destruir a los Snatchers.

   Ahora: La única arma de fuego autorizada capaz de destruir a los Snatchers.

57. `SAT_024_B030.json` · `20833`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Its pollen is larger than ordinary cedar pollen and resembles snow, giving Snow Cedar its name.

   Antes: Su polen es más grande que el polen ordinario de cedro y se parece a la nieve, por lo que cedro de las nieves recibe su nombre.

   Ahora: Su polen es mayor que el del cedro común y parece nieve. De ahí el nombre de cedro de las nieves.

58. `SAT_024_B030.json` · `22406`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Its use has spread rapidly among young people since the late 2030s. It suppresses the release of brain chemicals, and prolonged use

   Antes: Su uso se ha extendido rápidamente entre los jóvenes desde finales de los años 2030

   Ahora: Su consumo se extendió entre los jóvenes a finales de la década de 2030. Inhibe la liberación de sustancias químicas cerebrales y su uso prolongado

59. `SAT_024_B030.json` · `23329`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): A superconducting linear-motor train.

   Antes: Un tren de motor superconductor.

   Ahora: Un tren con motor lineal superconductor.

60. `SAT_024_B030.json` · `23378`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): It served the city for forty years after the war, but was discontinued as the South became a slum and the Automated Traffic System took over.

   Antes: Sirvió a la ciudad durante cuarenta años después de la guerra, pero fue descontinuado cuando el Sur se convirtió en un barrio pobre y el Sistema Automático de Tráfico asumió el control.

   Ahora: Prestó servicio durante cuarenta años tras la guerra. Dejó de funcionar cuando el sur se empobreció y se implantó el Sistema Automático de Tráfico.

61. `SAT_024_B030.json` · `24475`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Immigrants and people who entered illegally, said to account for over 25% of the city's population, therefore cannot use driverless taxis.

   Antes: Se dice que los inmigrantes y las personas que entraron ilegalmente, suponen más del 25% de la población de la ciudad, por lo tanto no pueden usar taxis sin conductor.

   Ahora: Se calcula que los inmigrantes y las personas sin permiso de residencia superan el 25 % de la población. Por eso, no pueden usar taxis sin conductor.

62. `SAT_024_B030.json` · `27478`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): A device that records dreams. It uses brainwave signals and other data to reconstruct and record sights, sounds, tastes, touch, and other sensations.

   Antes: Un dispositivo que registra sueños, utiliza señales de ondas cerebrales y otros datos para reconstruir y grabar vistas, sonidos, gustos, tacto y otras sensaciones.

   Ahora: Dispositivo que graba sueños. Reconstruye imágenes, sonidos, sabores y otras sensaciones a partir de las ondas cerebrales y otros datos.

63. `SAT_024_B030.json` · `28935`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): They first appeared in a commercial for a different purpose. Media attention then sparked a huge craze for Purse Pets.

   Antes: Aparecieron por primera vez en un comercial con un propósito diferente.

   Ahora: Aparecieron en un anuncio con otro propósito. Después, la atención de los medios desató la fiebre por las mascotas-bolso.

64. `SAT_024_B030.json` · `29783`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): With the city's seas polluted, this new form of surfing based on aerodynamics has excited a new generation of surfers.

   Antes: Con los mares de la ciudad contaminados, esta nueva forma de surf basada en la aerodinámica ha excitado a una nueva generación de surfistas.

   Ahora: La contaminación del mar ha impulsado esta nueva modalidad de surf, basada en la aerodinámica, que entusiasma a una nueva generación de surfistas.

65. `SAT_024_B030.json` · `29888`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): All it takes is protective gear, an air surfboard, and a simple airwave generator, called an Air Wave System,

   Antes: Todo lo que se necesita es equipo de protección, una tabla de surf de aire y un simple generador de ondas de aire, llamado Sistema de Ondas de Aire,

   Ahora: Solo hacen falta protecciones, una tabla de surf aéreo y un generador de ondas de aire, llamado Sistema de Ondas Aéreas,

66. `SAT_024_B030.json` · `30205`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): A sport involving riding genetically engineered winged horses called Dragon Horses.

   Antes: Un deporte que involucra montar caballos con alas genéticamente modificadas llamados Caballos Dragón.

   Ahora: Deporte que consiste en montar caballos alados modificados genéticamente, llamados caballos dragón.

67. `SAT_025_B040.json` · `6966`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B040.

   Original (inglés): The Chief will tell you off again!

   Antes: ¡El Jefe te lo dirá otra vez!

   Ahora: ¡El jefe volverá a echarte la bronca!

68. `SAT_025_B040.json` · `7356`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Masaya Shiraishi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Personality: High-strung and out of control. Role: Cutscene CG.

   Antes: Personalidad: Excitada y fuera de control. Rol: Escena de corte.

   Ahora: Carácter: nervioso y descontrolado. Función: gráficos de las escenas de vídeo.

69. `SAT_025_B040.json` · `7988`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Tacchan. Born July 4, 1972. Cancer. Blood type B.

   Antes: Tacchan, nacido el 4 de julio de 1972.

   Ahora: Tacchan, nacido el 4 de julio de 1972. Cáncer. Grupo sanguíneo B.

70. `SAT_025_B040.json` · `8177`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Tacchan. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 20-4673.

   Antes: Teléfono de vídeo: 20-4673.

   Ahora: Videoteléfono: 20-4673.

71. `SAT_025_B040.json` · `8439`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Kazuki Araki. Born March 14, 1973. Pisces. Blood type AB.

   Antes: Kazuki Araki, nacido el 14 de marzo de 1973.

   Ahora: Kazuki Araki, nacido el 14 de marzo de 1973. Piscis. Grupo sanguíneo AB.

72. `SAT_025_B040.json` · `8676`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Kazuki Araki. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 88-0236.

   Antes: Teléfono de vídeo: 88-0236.

   Ahora: Videoteléfono: 88-0236.

73. `SAT_025_B040.json` · `8723`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Takayuki Ando. Born August 21, 1973. Leo. Blood type B.

   Antes: Takayuki Ando, nacido el 21 de agosto de 1973.

   Ahora: Takayuki Ando, nacido el 21 de agosto de 1973. Leo. Grupo sanguíneo B.

74. `SAT_025_B040.json` · `8936`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Takayuki Ando. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 76-1234.

   Antes: Teléfono de vídeo: 76-1234.

   Ahora: Videoteléfono: 76-1234.

75. `SAT_025_B040.json` · `9322`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Yohei Kiyohara. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Message: Tell everyone how great Snatcher is!

   Antes: Mensaje: ¡Dígale a todo el mundo cuánto es genial Snatcher!

   Ahora: Mensaje: ¡Contadle a todos lo bueno que es Snatcher!

76. `SAT_025_B040.json` · `9397`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Yohei Kiyohara. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 49-8946.

   Antes: Telefono de vídeo: 49-8946.

   Ahora: Videoteléfono: 49-8946.

77. `SAT_025_B040.json` · `9740`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Hideo Kojima. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): I hope playing this game will stay with you too, as a cherished memory of your youth.

   Antes: Espero que jugar este juego se quede contigo también, como un precioso recuerdo de tu juventud.

   Ahora: Espero que jugar a este juego también se convierta en un recuerdo entrañable de vuestra juventud.

78. `SAT_025_B040.json` · `9839`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Rieko Komatsubara. Born March 12, 1974. Pisces. Blood type A.

   Antes: Rieko Komatsubara, nacida el 12 de marzo de 1974.

   Ahora: Rieko Komatsubara, nacida el 12 de marzo de 1974. Piscis. Grupo sanguíneo A.

79. `SAT_025_B040.json` · `9918`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Rieko Komatsubara. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Role: I drew pixel art. Personality: Pachislot gambler.

   Antes: Rol: dibujó arte de píxeles. Personalidad: jugador de pachislot.

   Ahora: Función: dibujé gráficos de píxeles. Afición: jugar al pachislot.

80. `SAT_025_B040.json` · `10127`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Yumiko Takahashi. Born January 26, 1975. Aquarius. Blood type A.

   Antes: Yumiko Takahashi, nacida el 26 de enero de 1975.

   Ahora: Yumiko Takahashi, nacida el 26 de enero de 1975. Acuario. Grupo sanguíneo A.

81. `SAT_025_B040.json` · `10265`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Yumiko Takahashi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Message: I'm new here. Please don't bring up the other person with my name. (Sob.) Someone give me some fresh music.

   Antes: Mensaje: Soy nuevo aquí. Por favor no menciones a la otra persona con mi nombre. (Sob.) Alguien me dé música fres

   Ahora: Mensaje: Soy nueva aquí. No me comparéis con mi tocaya. (Sollozos). Que alguien me dé música nueva.

82. `SAT_025_B040.json` · `10368`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Yumiko Takahashi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 15-9360.

   Antes: Telefono de vídeo: 15-9360.

   Ahora: Videoteléfono: 15-9360.

83. `SAT_025_B040.json` · `10415`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Makoto Toyama. Born September 27, 1970. Libra. Blood type O.

   Antes: Makoto Toyama, nacido el 27 de septiembre de 1970.

   Ahora: Makoto Toyama, nacido el 27 de septiembre de 1970. Libra. Grupo sanguíneo O.

84. `SAT_025_B040.json` · `10494`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Makoto Toyama. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Personality: Tired. Role: Storyboards, original artwork, pixel art.

   Antes: Personalidad: Cansado. Papel: cuadros de cuentos, arte original, arte de píxeles.

   Ahora: Personalidad: cansado. Función: guion gráfico, ilustraciones originales y gráficos de píxeles.

85. `SAT_025_B040.json` · `10561`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Makoto Toyama. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Message: I'd like to work on an original game next. But it might be another port.

   Antes: Me gustaría trabajar en un juego original, pero podría ser otro puerto.

   Ahora: Me gustaría trabajar en un juego original, pero puede que me toque otra adaptación.

86. `SAT_025_B040.json` · `10638`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Makoto Toyama. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 13-0246.

   Antes: Telefono de vídeo: 13-0246.

   Ahora: Videoteléfono: 13-0246.

87. `SAT_025_B040.json` · `10685`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Naoya Hatsumi. Born April 7, 1969. Aries. Blood type O.

   Antes: Naoya Hatsumi, nacido el 7 de abril de 1969.

   Ahora: Naoya Hatsumi, nacido el 7 de abril de 1969. Aries. Grupo sanguíneo O.

88. `SAT_025_B040.json` · `10917`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Atsushi Mizutani. Born December 10, 1971. Sagittarius. Blood type A.

   Antes: Atsushi Mizutani, nacido el 10 de diciembre de 1971.

   Ahora: Atsushi Mizutani, nacido el 10 de diciembre de 1971. Sagitario. Grupo sanguíneo A.

89. `SAT_025_B040.json` · `10992`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Atsushi Mizutani. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Personality: Pretty cool! Message: If you'd like to make me happy,

   Antes: Personalidad: Muy bien. Mensaje: Si quieres hacerme feliz,

   Ahora: Carácter: ¡muy guay! Mensaje: Si queréis hacerme feliz,

90. `SAT_025_B040.json` · `11065`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Atsushi Mizutani. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): write to Konami Customer Service, "Make Mizutani Happy" desk. Women only. Please use a reply-paid postcard.

   Antes: escriba al servicio de atención al cliente de Konami, "Make Mizutani Happy" escritorio. Sólo para mujeres. Por favor, use una postal pagada con respuesta.

   Ahora: escribid al servicio de atención al cliente de Konami, sección "Haz feliz a Mizutani". Solo para mujeres. Incluid una postal de respuesta franqueada.

91. `SAT_025_B040.json` · `11201`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Kensuke Yoshitomi. Born June 29, 1972. Cancer. Blood type O.

   Antes: Kensuke Yoshitomi, nacido el 29 de junio de 1972.

   Ahora: Kensuke Yoshitomi, nacido el 29 de junio de 1972. Cáncer. Grupo sanguíneo O.

92. `SAT_025_B040.json` · `11276`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Kensuke Yoshitomi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Personality: Depends on the day. Role: Scenario.

   Antes: Personalidad: depende del día.

   Ahora: Personalidad: depende del día. Función: guion.

93. `SAT_025_B040.json` · `11430`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Kensuke Yoshitomi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 53-0216.

   Antes: Telefono de vídeo: 53-0216.

   Ahora: Videoteléfono: 53-0216.

94. `SAT_025_B040.json` · `11759`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de God Adachi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Lately I've been riding a Cub. My cool helmet gets everyone's attention. I get attention without it, too.

   Antes: Recientemente he estado montando un Cub y mi casco atractivo llama la atención de todos.

   Ahora: Últimamente voy en una Cub. Mi casco tan chulo llama la atención de todos. Aunque sin él también la llamo.

95. `SAT_025_B040.json` · `11874`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de God Adachi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 33-5164.

   Antes: Teléfono de vídeo: 33-5164.

   Ahora: Videoteléfono: 33-5164.

96. `SAT_025_B040.json` · `12102`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Sun Kida. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 36-4892.

   Antes: Teléfono de vídeo: 36-4892.

   Ahora: Videoteléfono: 36-4892.

97. `SAT_025_B040.json` · `12149`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Hiroe Noguchi. Born October 12, 1972. Libra. Blood type O.

   Antes: Hiroe Noguchi, nacido el 12 de octubre de 1972.

   Ahora: Hiroe Noguchi, nacida el 12 de octubre de 1972. Libra. Grupo sanguíneo O.

98. `SAT_025_B040.json` · `12279`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Hiroe Noguchi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Message: I only joined the company this year. When I arrived, I didn't know the first thing about anything.

   Antes: Mensaje: Sólo me uní a la compañía este año. Cuando llegué, no sabía la primera cosa sobre nada.

   Ahora: Mensaje: Entré en la empresa este año. Cuando llegué, no sabía nada de nada.

99. `SAT_025_B040.json` · `12374`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Hiroe Noguchi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): But lately I've started figuring things out. And now I'm worried.

   Antes: Pero últimamente he empezado a descubrir cosas y ahora estoy preocupado.

   Ahora: Pero últimamente voy entendiendo cómo funcionan las cosas. Y eso me preocupa.

100. `SAT_025_B040.json` · `12451`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Hiroe Noguchi. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 90-9085.

   Antes: Teléfono de vídeo: 90-9085.

   Ahora: Videoteléfono: 90-9085.

101. `SAT_025_B040.json` · `12498`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Noritada "NOR" Matsukawa. Born September 20, 1969. Virgo. Blood type B.

   Antes: Noritada "NOR" Matsukawa, nacido el 20 de septiembre de 1969.

   Ahora: Noritada "NOR" Matsukawa, nacido el 20 de septiembre de 1969. Virgo. Grupo sanguíneo B.

102. `SAT_025_B040.json` · `12910`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Takao Yamagishi' ▽. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): ▽Message Don't call me 'Yaba'! (sob) Folk far more intense than me are countless.

   Antes: ▽¡No me llames 'Yaba'! ¡La gente mucho más intensa que yo son innumerables.

   Ahora: ▽Mensaje: ¡No me llaméis 'Yaba'! (Sollozos). Hay muchísima gente más intensa que yo.

103. `SAT_025_B040.json` · `13647`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Tadaaki Tsunashima' ▽. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 47-0314.

   Antes: Telefono de vídeo: 47-0314.

   Ahora: Videoteléfono: 47-0314.

104. `SAT_025_B040.json` · `13897`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Mihoko Kimura' ▽. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Videophone: 13-5953.

   Antes: Telefono de vídeo: 13-5953.

   Ahora: Videoteléfono: 13-5953.

105. `SAT_025_B040.json` · `14990`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Saki Nijino' ▽. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): ▽Height 156cm ▽Measurements B 81cm W 59cm H 82cm

   Antes: ▽Altura de 156 cm ▽Mediciones B 81cm W 59cm H 82cm

   Ahora: ▽Altura: 156 cm. ▽Medidas: pecho, 81 cm; cintura, 59 cm; caderas, 82 cm.

106. `SAT_025_B040.json` · `15110`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): Kazuhisa Hashimoto. Born November 16, 1958. Scorpio. Blood type B.

   Antes: Kazuhisa Hashimoto. Nacido el 16 de noviembre de 1958. Escorpio.

   Ahora: Kazuhisa Hashimoto. Nacido el 16 de noviembre de 1958. Escorpio. Grupo sanguíneo B.

107. `SAT_025_B040.json` · `15547`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Kazuhisa Hashimoto. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): She ought to be an ordinary girl, but somehow she keeps getting caught up in trouble.

   Antes: Debería ser una chica ordinaria, pero de alguna manera se queda atrapada en problemas.

   Ahora: Debería ser una chica corriente, pero siempre acaba metida en líos.

108. `SAT_025_B040.json` · `16120`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Isabella Velvet. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Bust: 87 centimeters. Waist: 59 centimeters. Hips: 88 centimeters.

   Antes: Bust: 87 centímetros. cintura: 59 centímetros. caderas: 88 centímetros.

   Ahora: Pecho: 87 centímetros. Cintura: 59 centímetros. Caderas: 88 centímetros.

109. `SAT_025_B040.json` · `16376`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Ivan Rodriguez. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): His home was searched on suspicion of being a Snatcher. Arrested for illegal drug possession.

   Antes: Su casa fue registrada por sospecha de ser un Snatcher y fue arrestada por posesión ilegal de drogas.

   Ahora: Registraron su casa por sospechar que era un Snatcher. Lo detuvieron por posesión ilegal de drogas.

110. `SAT_025_B040.json` · `19165`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Mika Slayton. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Height: 167 centimeters. Blood type A.

   Antes: Alto: 167 centímetros. Tipo sanguíneo A.

   Ahora: Altura: 167 centímetros. Grupo sanguíneo A.

111. `SAT_025_B040.json` · `19369`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Metal Gear. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Height: 980 mm. Length: 310 mm. Width: 530 mm, including monitor.

   Antes: Alturas: 980 mm. Longeza: 310 mm. Ancho: 530 mm, incluido el monitor.

   Ahora: Altura: 980 mm. Longitud: 310 mm. Ancho: 530 mm, incluido el monitor.

112. `SAT_025_B040.json` · `19856`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Lisa Nielsen. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Age: 25. Homemaker. Husband: Freddy, age 29.

   Antes: Edad: 25 años, trabajadora doméstica, esposo: Freddy, de 29 años.

   Ahora: Edad: 25 años. Ama de casa. Marido: Freddy, de 29 años.

113. `SAT_025_B040.json` · `19901`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Lisa Nielsen. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Identified as a Snatcher during an investigation and eliminated by JUNKER Gillian Seed.

   Antes: Identificado como un Snatcher durante una investigación y eliminado por JUNKER Gillian Seed.

   Ahora: Identificada como un Snatcher durante una investigación y eliminada por el agente de JUNKER Gillian Seed.

114. `SAT_025_B040.json` · `20232`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Catherine Gibson. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Age: 14. Jean Jack Gibson's only daughter.

   Antes: La única hija de Jean Jack Gibson.

   Ahora: Edad: 14 años. Hija única de Jean Jack Gibson.

115. `SAT_025_B040.json` · `20582`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Jean Jack Gibson. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Age: 55. JUNKER Runner. Wife: Alice, deceased. Eldest daughter: Catherine, age 14.

   Antes: Edad: 55La esposa, Alice, fallecida, la hija mayor, Catherine, de 14 años.

   Ahora: Edad: 55. Agente de campo de JUNKER. Esposa: Alice, fallecida. Hija mayor: Catherine, de 14 años.

116. `SAT_025_B040.json` · `21652`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): 'By design' Dubious sayings 7 It's a bug!!!

   Antes: ¡'Por diseño' Dicciones dudosas 7 Es un insecto!!!

   Ahora: "Era intencionado". Excusas dudosas, número 7: ¡Es un fallo!

117. `SAT_025_B040.json` · `23412`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Rika Deckard. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Believed to have been caught in the attack targeting her father, JUNKER Schultz Deckard.

   Antes: Se cree que fue capturada en el ataque dirigido a su padre, JUNKER Schultz Deckard.

   Ahora: Se cree que murió en el ataque dirigido contra su padre, el agente de JUNKER Schultz Deckard.

118. `SAT_025_B040.json` · `24318`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Brian O'Connor. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): His body was found at the mouth of the Ina River. The autopsy showed he had been dead for about twelve days.

   Antes: Su cuerpo fue encontrado en la desfile del río Ina y la autopsia mostró que había estado muerto durante 12 días.

   Ahora: Hallaron su cadáver en la desembocadura del río Ina. La autopsia reveló que llevaba unos doce días muerto.

119. `SAT_026_B050.json` · `2941`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B050.

   Original (inglés): In the Saturn's Memory Manager screen, erase other data or copy it to the cartridge RAM and then restart the game.

   Antes: En la pantalla del administrador de memoria de Saturno, borra otros datos o copia la información a la memoria RAM del cartucho y luego reinicia el juego.

   Ahora: En la pantalla del administrador de memoria de Saturn, borra otros datos o copia la información a la memoria RAM del cartucho y luego reinicia el juego.

120. `SAT_027_B060.json` · `10129`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): What was the number for that old man outside Ivan's house?

   Antes: ¿Cuál era el número de ese anciano fuera de la casa de Ivan?

   Ahora: ¿Cuál era el número de ese anciano fuera de la casa de Iván?

121. `SAT_027_B060.json` · `11431`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): You just repeated it back to me.

   Antes: Acabas de repetirlo a mí.

   Ahora: Solo has repetido lo que he dicho.

122. `SAT_027_B060.json` · `11480`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): That's an obscure choice, but

   Antes: Esa es una elección oscura, pero

   Ahora: Es una respuesta poco conocida, pero

123. `SAT_027_B060.json` · `11729`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): Careful you don't catch it.

   Antes: Tenga cuidado de no atraparlo.

   Ahora: Cuidado, no se te vaya a pegar.

124. `SAT_027_B060.json` · `12065`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): Don't stand me up this time! Get over here!

   Antes: ¡No me hagas esperar esta vez! Ven aquí!

   Ahora: ¡Esta vez no me dejes plantado! ¡Ven aquí!

125. `SAT_027_B060.json` · `12317`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B060.

   Original (inglés): Huh? Well, I'm a well-read man.

   Antes: Huh? Bueno, soy un hombre bien leído.

   Ahora: ¿Eh? Bueno, soy un hombre culto.

126. `SAT_027_B060.json` · `13186`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Jamie Seed / Lorraine (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B060.

   Original (inglés): Oh, Jamie? You answered.

   Antes: Oh, Jamie? Has contestado.

   Ahora: ¿Jamie? Has contestado.

127. `SAT_027_B060.json` · `16100`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): Altamira? No, never.

   Antes: Altamira? No, nunca.

   Ahora: ¿Altamira? No, nunca.

128. `SAT_027_B060.json` · `19279`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Jamie Seed / Lorraine (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B060.

   Original (inglés): Hurry, Jamie! Come on!

   Antes: ¡Apúrate, Jamie! Vamos.

   Ahora: ¡Date prisa, Jamie! ¡Vamos!

129. `SAT_027_B060.json` · `20166`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): You idiot! Of course not!

   Antes: ¡Tú idiota, por supuesto que no!

   Ahora: ¡Idiota! ¡Claro que no!

130. `SAT_027_B060.json` · `23055`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): Sunscreen? You don't need that this time of year.

   Antes: Protector solar? No lo necesitas esta época del año.

   Ahora: ¿Protector solar? No hace falta en esta época del año.

131. `SAT_028_B070.json` · `8007`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B070.

   Original (inglés): I'll save Jamie's home as 01 and Neo Kobe Pharmaceutical Lab as 02.

   Antes: Guardaré la casa de Jamie como 01 y Neo Kobe Pharmaceutical Lab como 02.

   Ahora: Guardaré la casa de Jamie como 01 y el laboratorio de Neo Kobe Pharma como 02.

132. `SAT_028_B070.json` · `9250`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B070.

   Original (inglés): That's the number for the old man outside Ivan's house.

   Antes: Ese es el número del anciano fuera de la casa de Ivan.

   Ahora: Ese es el número del anciano fuera de la casa de Iván.

133. `SAT_028_B070.json` · `9921`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B070.

   Original (inglés): Careful you don't catch it.

   Antes: Tenga cuidado de no atraparlo.

   Ahora: Cuidado, no se te vaya a pegar.

134. `SAT_028_B070.json` · `10584`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B070.

   Original (inglés): Huh? What's that symbol?

   Antes: Huh? ¿Qué es ese símbolo?

   Ahora: ¿Eh? ¿Qué es ese símbolo?

135. `SAT_028_B070.json` · `16996`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B070.

   Original (inglés): Sometimes I catch a faint glimpse. But it disappears when I try to remember.

   Antes: A veces tengo un vistazo fugaz, pero desaparece cuando intento recordarlo.

   Ahora: A veces me vienen recuerdos fugaces, pero se desvanecen cuando intento recordar.

136. `SAT_028_B070.json` · `21678`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B070.

   Original (inglés): OLEEN? I've never heard of it. Is it on this island?

   Antes: OLEEN? Nunca la he oído. ¿Está en esta isla?

   Ahora: ¿OLEEN? Nunca he oído ese nombre. ¿Está en esta isla?

137. `SAT_029_B080.json` · `12234`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): What? You've made no progress at all! Start by checking Gibson's belongings in the Squad room.

   Antes: ¿Qué? ¡No has avanzado en absoluto! Empieza revisando las pertenencias de Gibson en la sala de escuadrones.

   Ahora: ¿Qué? ¡No has avanzado en absoluto! Empieza revisando las pertenencias de Gibson en la sala de agentes.

138. `SAT_029_B080.json` · `14125`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): If Ivan is innocent, let's try the other suspect.

   Antes: Si Ivan es inocente, probemos al otro sospechoso.

   Ahora: Si Iván es inocente, probemos al otro sospechoso.

139. `SAT_029_B080.json` · `14291`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Solve the mystery of "Search the house!"

   Antes: Resolver el misterio de "Buscar la casa!"

   Ahora: Resuelve el misterio de "Busca en la casa".

140. `SAT_029_B080.json` · `14427`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): There may be a clue in his desk in the Squad room.

   Antes: Puede haber una pista en su escritorio de la sala de escuadrones.

   Ahora: Puede haber una pista en su escritorio de la sala de agentes.

141. `SAT_029_B080.json` · `14617`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): You must retrace Gibson's steps. Look into his personal life!

   Antes: Debes rehacer los pasos de Gibson. ¡Mira su vida personal!

   Ahora: Debes seguir los pasos de Gibson. ¡Investiga su vida personal!

142. `SAT_029_B080.json` · `15046`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Look into his personal life. Start with the Squad room and his home.

   Antes: Investiga su vida personal. Comienza por la sala de escuadrones y su casa.

   Ahora: Investiga su vida personal. Empieza por la sala de agentes y su casa.

143. `SAT_029_B080.json` · `15946`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B080.

   Original (inglés): Gillian, I hear you behaved indecently toward Catherine! Shame on you! She's just a child!

   Antes: Gillian, he oído que te has comportado indecentemente con Catherine! ¡Qué vergüenza, es solo una niña!

   Ahora: ¡Gillian, me he enterado de lo que le has hecho a Catherine! ¡Debería darte vergüenza! ¡Es solo una niña!

144. `SAT_029_B080.json` · `18231`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B080.

   Original (inglés): (The Chief doesn't know? He must not have been very close to Gibson.)

   Antes: (El jefe no lo sabe? No debe haber estado muy cerca de Gibson.)

   Ahora: (¿El jefe no lo sabe? No debía de tener mucha confianza con Gibson.)

145. `SAT_029_B080.json` · `19070`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Hey! Stop playing with that and get back to the investigation! Seed!

   Antes: ¡Oye! ¡Deja de jugar con eso y vuelve a la investigación! ¡Semilla!

   Ahora: ¡Oye! ¡Deja de jugar con eso y vuelve a la investigación! ¡Seed!

146. `SAT_029_B080.json` · `19302`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): If it isn't Ivan, investigate the other man.

   Antes: Si no es Ivan, investiga al otro hombre.

   Ahora: Si no es Iván, investiga al otro hombre.

147. `SAT_029_B080.json` · `22855`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): A restaurant that serves whale meat? Do those still exist? I haven't heard of any lately.

   Antes: Un restaurante que sirve carne de ballena? ¿Esos todavía existen? No he oído hablar de nada últimamente.

   Ahora: ¿Un restaurante que sirve carne de ballena? ¿Aún quedan? Hacía tiempo que no oía hablar de ninguno.

148. `SAT_029_B080.json` · `23526`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): I've heard of it. The market that sells everything, right? It started under Kobe's elevated railway.

   Antes: El mercado que vende todo comenzó bajo el tren elevado de Kobe.

   Ahora: Me suena. El mercado que vende de todo, ¿no? Empezó bajo las vías elevadas de Kobe.

149. `SAT_029_B080.json` · `23876`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B080.

   Original (inglés): I'll catch whoever killed Gibson, Mika. I promise.

   Antes: Captaré a quien haya matado a Gibson, Mika, lo prometo.

   Ahora: Atraparé a quien haya matado a Gibson, Mika. Te lo prometo.

150. `SAT_029_B080.json` · `25847`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B080.

   Original (inglés): (Caught! She's got a good nose. I'd better be careful.)

   Antes: Tiene una buena nariz. Mejor tener cuidado.

   Ahora: (¡Me ha pillado! Tiene buen olfato. Más me vale tener cuidado.)

151. `SAT_029_B080.json` · `26940`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): Come to think of it, (Jamie's videophone number is at my home.)

   Antes: Cuando lo pienso, (El número de videoteléfono de Jamie está en mi casa.)

   Ahora: Ahora que lo pienso, (el número de videoteléfono de Jamie está en mi casa.)

152. `SAT_029_B080.json` · `27167`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B080.

   Original (inglés): Hey, Gillian. What's up? You're working hard.

   Antes: Oye, Gillian, ¿qué pasa?

   Ahora: Eh, Gillian, ¿qué tal? Veo que estás trabajando duro.

153. `SAT_029_B080.json` · `29654`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Yes. They gave me brain-boosting drugs when I was young.

   Antes: Sí, me dieron drogas para aumentar el cerebro cuando era joven.

   Ahora: Sí. De joven me daban fármacos para aumentar mi capacidad intelectual.

154. `SAT_029_B080.json` · `30283`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Poor Catherine. She's had so much sorrow.

   Antes: La pobre Catherine, ha tenido tanta tristeza.

   Ahora: La pobre Catherine ha sufrido mucho.

155. `SAT_029_B080.json` · `36168`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Some capsules and

   Antes: Algunos cápsulas y

   Ahora: Unas cápsulas y

156. `SAT_029_B080.json` · `36205`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): a disk.

   Antes: a el disco.

   Ahora: un disquete.

157. `SAT_029_B080.json` · `36244`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): There are capsules and a disk in the drawer.

   Antes: Hay algunos cápsulas y un el disco en el cajón.

   Ahora: Hay unas cápsulas y un disquete en el cajón.

158. `SAT_029_B080.json` · `36458`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): I'll keep the chess piece.

   Antes: Me quedaré con el pieza de ajedrez.

   Ahora: Me quedaré con la pieza de ajedrez.

159. `SAT_029_B080.json` · `36816`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): The Shooting range.

   Antes: El campo de tiro.

   Ahora: La galería de tiro.

160. `SAT_029_B080.json` · `37237`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): JUNKER's Eye is free. Would you like to practice?

   Antes: Ojo de JUNKER está libre. ¿Quieres entrenar?

   Ahora: El JUNKER Eye está libre. ¿Quieres entrenar?

161. `SAT_029_B080.json` · `37330`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): JUNKER's Eye training equipment is installed here.

   Antes: El equipo de entrenamiento Ojo de JUNKER está instalado aquí.

   Ahora: Aquí está instalado el simulador de tiro JUNKER Eye.

162. `SAT_029_B080.json` · `37414`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): We're the only ones in the Shooting range.

   Antes: Somos los únicos en el campo de tiro.

   Ahora: Somos los únicos en la galería de tiro.

163. `SAT_029_B080.json` · `37616`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Only shoot the Snatchers.

   Antes: Sólo dispare a los Snatchers.

   Ahora: Dispara solo a los Snatchers.

164. `SAT_029_B080.json` · `37869`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Saving here will pick up noise from the shooting booths.

   Antes: Guardar aquí recogerá ruido de las cabinas de tiro.

   Ahora: Si guardas aquí, las cabinas de tiro provocarán interferencias.

165. `SAT_029_B080.json` · `38110`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): But only shoot the Snatchers.

   Antes: Pero solo dispare a los Snatchers.

   Ahora: Pero dispara solo a los Snatchers.

166. `SAT_029_B080.json` · `38412`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Starting the Super Runner level training program.

   Antes: Comenzando el Nivel de Super agente de campo programa de formación

   Ahora: Iniciando el programa de entrenamiento de nivel experto.

167. `SAT_029_B080.json` · `38600`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Let's begin JUNKER's Eye.

   Antes: Empecemos El ojo de JUNKER

   Ahora: Empecemos con el JUNKER Eye.

168. `SAT_029_B080.json` · `38667`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Let's raise JUNKER's Eye to the highest level.

   Antes: Levantemos el ojo de JUNKER al nivel más alto

   Ahora: Subamos la dificultad del JUNKER Eye al nivel más alto.

169. `SAT_029_B080.json` · `38801`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Let's raise JUNKER's Eye to the highest level again.

   Antes: Levantemos el ojo de JUNKER al nivel más alto de nuevo

   Ahora: Volvamos a poner el JUNKER Eye al nivel más alto.

170. `SAT_029_B080.json` · `39005`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Let's raise JUNKER's Eye to intermediate.

   Antes: Levantemos el ojo de JUNKER a nivel intermedio

   Ahora: Subamos la dificultad del JUNKER Eye a intermedio.

171. `SAT_029_B080.json` · `39107`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Let's raise JUNKER's Eye to intermediate again.

   Antes: Levantemos el ojo de JUNKER a intermedio de nuevo.

   Ahora: Volvamos a poner el JUNKER Eye en intermedio.

172. `SAT_029_B080.json` · `39947`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B080.

   Original (inglés): You're already registered as a JUNKER, Gillian. You can use it anytime.

   Antes: Ya estás registrada como JUNKER, Gillian.

   Ahora: Ya estás registrado como JUNKER, Gillian. Puedes usarlo cuando quieras.

173. `SAT_029_B080.json` · `40026`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B080.

   Original (inglés): Go ahead, Gillian. You're already registered and can use it anytime.

   Antes: Vamos, Gillian, ya estás registrada y puedes usarla en cualquier momento.

   Ahora: Adelante, Gillian. Ya estás registrado y puedes usarlo cuando quieras.

174. `SAT_029_B080.json` · `42009`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): It really does look like Ivan.

   Antes: Realmente se parece a Ivan.

   Ahora: Realmente se parece a Iván.

175. `SAT_029_B080.json` · `42099`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): Home? Come to think of it, I don't have a home to go back to.

   Antes: Si lo pienso, no tengo un hogar al que volver.

   Ahora: Ahora que lo pienso, no tengo un hogar al que volver.

176. `SAT_029_B080.json` · `42338`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): Don't make it sound so bad. Those were necessary expenses.

   Antes: No lo hagas sonar tan mal, fueron gastos necesarios.

   Ahora: No lo digas así. Eran gastos necesarios.

177. `SAT_029_B080.json` · `42512`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

178. `SAT_031_B0A0.json` · `1365`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Ivan's home

   Antes: Casa de Ivan

   Ahora: Casa de Iván

179. `SAT_031_B0A0.json` · `1396`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0A0.

   Original (inglés): Ivan's in the clear. We've got no more business with him.

   Antes: Ivan está libre, no tenemos más asuntos con él.

   Ahora: Iván está libre, no tenemos más asuntos con él.

180. `SAT_031_B0A0.json` · `1750`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0A0.

   Original (inglés): We're at Ivan Rodriguez's apartment. What now?

   Antes: Estamos en el apartamento de Ivan Rodríguez. ¿Y ahora?

   Ahora: Estamos en el apartamento de Iván Rodríguez. ¿Y ahora?

181. `SAT_031_B0A0.json` · `2096`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0A0.

   Original (inglés): All right. We're heading to Ivan Rodriguez's apartment.

   Antes: Nos dirigimos al apartamento de Ivan Rodríguez.

   Ahora: Nos dirigimos al apartamento de Iván Rodríguez.

182. `SAT_032_B0B0.json` · `6157`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

183. `SAT_032_B0B0.json` · `7421`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): It looks like Jamie when she was young. Where was this taken? I can't remember at all.

   Antes: Parece a Jamie cuando era joven. ¿Dónde fue tomada?

   Ahora: Parece Jamie de joven. ¿Dónde se hizo esta foto? No lo recuerdo en absoluto.

184. `SAT_032_B0B0.json` · `7971`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): Shut up. It really stings coming from a robot.

   Antes: Cállate. Duele venir de un robot.

   Ahora: Cállate. Que me lo diga un robot duele aún más.

185. `SAT_032_B0B0.json` · `9492`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): Well, take good care of her photo.

   Antes: Bueno, cuide bien su foto.

   Ahora: Bueno, cuida bien su foto.

186. `SAT_032_B0B0.json` · `9867`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): It's better than Ivan's, isn't it?

   Antes: Es mejor que la de Ivan, ¿verdad?

   Ahora: Es mejor que la de Iván, ¿verdad?

187. `SAT_032_B0B0.json` · `10762`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): It's a micro-laser feather razor.

   Antes: Es una afeitadora de plumas micro láser.

   Ahora: Es una afeitadora de microláser de apurado impecable.

188. `SAT_032_B0B0.json` · `12902`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): You look fresh now.

   Antes: Te ves fresco ahora.

   Ahora: Ahora tienes mejor aspecto.

189. `SAT_032_B0B0.json` · `15510`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): It really does look like Ivan.

   Antes: Realmente se parece a Ivan.

   Ahora: Realmente se parece a Iván.

190. `SAT_032_B0B0.json` · `15600`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): Home? Come to think of it, I don't have a home to go back to.

   Antes: Si lo pienso, no tengo un hogar al que volver.

   Ahora: Ahora que lo pienso, no tengo un hogar al que volver.

191. `SAT_032_B0B0.json` · `15839`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): Don't make it sound so bad. Those were necessary expenses.

   Antes: No lo hagas sonar tan mal, fueron gastos necesarios.

   Ahora: No lo digas así. Eran gastos necesarios.

192. `SAT_033_B0C0.json` · `12555`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Catherine Gibson (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): Gillian Seed. I've just been assigned to JUNKER HQ.

   Antes: Gillian Seed, acabo de ser asignada a la sede de JUNKER.

   Ahora: Soy Gillian Seed. Acaban de destinarme al cuartel general de JUNKER.

193. `SAT_033_B0C0.json` · `13478`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

194. `SAT_033_B0C0.json` · `16652`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): Come in. It's good to see you again.

   Antes: Entra, es bueno verte de nuevo.

   Ahora: Entra. Me alegro de volver a verte.

195. `SAT_033_B0C0.json` · `18039`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): This is my father's study. I haven't touched anything since yesterday. It's just as he left it.

   Antes: Este es el estudio de mi padre. No he tocado nada desde ayer.

   Ahora: Este es el estudio de mi padre. No he tocado nada desde ayer. Está tal como lo dejó.

196. `SAT_033_B0C0.json` · `19271`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): It says, "JOY DIVISION. The store that has everything."

   Antes: Dice: "Joy DivisionLa tienda que lo tiene todo".

   Ahora: Dice: "Joy Division. La tienda que lo tiene todo".

197. `SAT_033_B0C0.json` · `20831`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): Motion detected! Something's approaching!

   Antes: ¡Se detectó movimiento! ¡Algo se acerca.

   Ahora: ¡Movimiento detectado! ¡Algo se acerca!

198. `SAT_033_B0C0.json` · `22612`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Catherine Gibson (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): Come on, take it off?!

   Antes: Vamos, ¿quién lo quita?

   Ahora: ¿Cómo que te la quites?

199. `SAT_033_B0C0.json` · `25350`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): I think that's the black market my father used to visit. He said you could find some great antiques there.

   Antes: Creo que ese es el mercado negro que solía visitar mi padre.

   Ahora: Creo que es el mercado negro al que iba mi padre. Decía que allí se encontraban antigüedades muy buenas.

200. `SAT_033_B0C0.json` · `27804`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): GAME OVER!!!!!

   Antes: FIN DE LA PARTIDA!!!!!

   Ahora: ¡FIN DE LA PARTIDA!

201. `SAT_033_B0C0.json` · `31345`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): He really does look like Ivan.

   Antes: Realmente se parece a Ivan.

   Ahora: Realmente se parece a Iván.

202. `SAT_033_B0C0.json` · `31435`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): Home. Come to think of it, I don't have a home to return to.

   Antes: Ven a pensar en ello, no tengo un hogar al que regresar.

   Ahora: Ahora que lo pienso, no tengo un hogar al que volver.

203. `SAT_033_B0C0.json` · `31674`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): Don't make it sound so bad. Those were necessary investigation expenses.

   Antes: No lo hagas sonar tan mal, fueron gastos de investigación necesarios.

   Ahora: No lo digas así. Eran gastos necesarios para la investigación.

204. `SAT_033_B0C0.json` · `31842`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): Take good care of it.

   Antes: Cuídate bien de él.

   Ahora: Cuídalo bien.

205. `SAT_034_B0D0.json` · `8610`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Huh? There's a videophone number here. 55-6677?

   Antes: ¿Huh? Aquí hay un número de videoteléfono. 55-6677?

   Ahora: ¿Eh? Aquí hay un número de videoteléfono. ¿55-6677?

206. `SAT_034_B0D0.json` · `10468`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

207. `SAT_034_B0D0.json` · `11023`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0D0.

   Original (inglés): How about picking up a woman?

   Antes: ¿Qué tal si recoges a una mujer?

   Ahora: ¿Por qué no intentas ligar con alguna mujer?

208. `SAT_034_B0D0.json` · `12248`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): You caught me. You're right. I made it up.

   Antes: Me has atrapado, tienes razón, lo invento.

   Ahora: Me has pillado. Tienes razón, me lo he inventado.

209. `SAT_034_B0D0.json` · `12909`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): GAME OVER?

   Antes: FIN DE LA PARTIDA?

   Ahora: ¿FIN DE LA PARTIDA?

210. `SAT_034_B0D0.json` · `15413`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): This is a business, you know. You'll have to make it worth my while.

   Antes: Esto es un negocio, ya sabes. Tendrás que hacerlo valer mi tiempo.

   Ahora: Esto es un negocio, ¿sabes? Tendrás que hacer que me compense.

211. `SAT_034_B0D0.json` · `21831`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0D0.

   Original (inglés): He really does look like Ivan.

   Antes: Realmente se parece a Ivan.

   Ahora: Realmente se parece a Iván.

212. `SAT_034_B0D0.json` · `21921`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0D0.

   Original (inglés): Home. Come to think of it, I don't have a home to return to.

   Antes: Ven a pensar en ello, no tengo un hogar al que regresar.

   Ahora: Ahora que lo pienso, no tengo un hogar al que volver.

213. `SAT_034_B0D0.json` · `22486`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0D0.

   Original (inglés): Don't make it sound so bad. Those were necessary investigation expenses.

   Antes: No lo hagas sonar tan mal, fueron gastos de investigación necesarios.

   Ahora: No lo digas así. Eran gastos necesarios para la investigación.

214. `SAT_035_B0E0.json` · `7542`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Mark

   Antes: ¿Símbolo

   Ahora: Símbolo

215. `SAT_035_B0E0.json` · `9589`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Make this the last one.

   Antes: Hágalo el último.

   Ahora: Que sea el último.

216. `SAT_035_B0E0.json` · `9614`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0E0.

   Original (inglés): Come on, cockroach! Turn!

   Antes: ¡Vamos, cucarachas!

   Ahora: ¡Vamos, cucaracha! ¡Gira!

217. `SAT_035_B0E0.json` · `10564`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

218. `SAT_035_B0E0.json` · `10820`

   Habla / emisor: Locutor (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Customer announcement. Would the customer from Okamoto...

   Antes: Anuncio del cliente. ¿Podría el cliente de Okamoto...

   Ahora: Aviso para los clientes. Se ruega al cliente de Okamoto...

219. `SAT_035_B0E0.json` · `13368`

   Habla / emisor: Dependiente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Oh, that? It's a porn video.

   Antes: Oh, eso? Es un video porno.

   Ahora: ¿Eso? Es un vídeo porno.

220. `SAT_035_B0E0.json` · `13858`

   Habla / emisor: Dependiente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): He seemed to be watching someone. Come to think of it, he kept asking about sunscreen.

   Antes: Parecía estar observando a alguien. Cuando lo pensé, seguía preguntando por el protector solar.

   Ahora: Parecía vigilar a alguien. Ahora que lo pienso, no paraba de preguntar por el protector solar.

221. `SAT_035_B0E0.json` · `14490`

   Habla / emisor: Dependiente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): I see. You know your stuff. OUTER HEAVEN is a popular costume pub.

   Antes: Ya veo, sabes lo que quieres. EL Outer Heaven es un popular bar de disfraces.

   Ahora: Ya veo que sabes del tema. El Outer Heaven es un bar de disfraces muy popular.

222. `SAT_035_B0E0.json` · `18183`

   Habla / emisor: Dependiente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Has the world gone mad? It's selling well in the middle of winter.

   Antes: ¿Se ha vuelto loco el mundo?

   Ahora: ¿Se ha vuelto loco el mundo? ¡Se vende de maravilla en pleno invierno!

223. `SAT_035_B0E0.json` · `18248`

   Habla / emisor: Dependiente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): A Chinese doctor came in the other day and bought our entire stock.

   Antes: Un doctor chino vino el otro día y se llevó toda nuestra stock.

   Ahora: Un médico chino vino el otro día y se llevó todas las existencias.

224. `SAT_035_B0E0.json` · `20767`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0E0.

   Original (inglés): He really does look like Ivan.

   Antes: Realmente se parece a Ivan.

   Ahora: Realmente se parece a Iván.

225. `SAT_035_B0E0.json` · `20857`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0E0.

   Original (inglés): Home. Come to think of it, I don't have a home to return to.

   Antes: Ven a pensar en ello, no tengo un hogar al que regresar.

   Ahora: Ahora que lo pienso, no tengo un hogar al que volver.

226. `SAT_036_B0F0.json` · `11927`

   Habla / emisor: Pregonero (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): Enough! Get lost!

   Antes: ¡Ya es suficiente!

   Ahora: ¡Ya basta! ¡Largo de aquí!

227. `SAT_036_B0F0.json` · `12803`

   Habla / emisor: Pregonero (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): Even so, I can't right now.

   Antes: Aún así, no puedo ahora.

   Ahora: Aun así, no puedo ahora.

228. `SAT_036_B0F0.json` · `15114`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0F0.

   Original (inglés): He really does look like Ivan.

   Antes: Realmente se parece a Ivan.

   Ahora: Realmente se parece a Iván.

229. `SAT_036_B0F0.json` · `15204`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0F0.

   Original (inglés): Home. Come to think of it, I don't have a home to return to.

   Antes: Ven a pensar en ello, no tengo un hogar al que regresar.

   Ahora: Ahora que lo pienso, no tengo un hogar al que volver.

230. `SAT_036_B0F0.json` · `15711`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B0F0.

   Original (inglés): (Why, you...!)

   Antes: (Por qué, usted...!)

   Ahora: (¡Pero serás...!)

231. `SAT_036_B0F0.json` · `16207`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

232. `SAT_037_B100.json` · `14301`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Dueño (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): 2,000?

   Antes: 2,000?

   Ahora: ¿2.000?

233. `SAT_037_B100.json` · `14937`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): He has no legs, just feet, but he can still pull off a pendulum swing. Pretty cool.

   Antes: No tiene piernas, solo pies, pero aún así puede hacer un colgante.

   Ahora: No tiene piernas, solo pies, pero aun así se las arregla para hacer el péndulo. Qué bueno.

234. `SAT_037_B100.json` · `15533`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Those two are Light and Pastel.

   Antes: Esos dos son Luz y Pastel.

   Ahora: Esos dos son Light y Pastel.

235. `SAT_037_B100.json` · `17303`

   Habla / emisor: Pastel (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Light...

   Antes: La luz...

   Ahora: Light...

236. `SAT_037_B100.json` · `21385`

   Habla / emisor: Isabella Velvet (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): I'll only say it once. 39-6004. Don't call before the afternoon.

   Antes: Sólo lo diré una vez. 39-6004No llames antes de la tarde.

   Ahora: Solo lo diré una vez: 39-6004. No llames antes de la tarde.

237. `SAT_037_B100.json` · `30595`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Dueño (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): So that's why Masquerade Hour caught on with those customers.

   Antes: Así que es por eso que la Hora de la Máscara atrapó a esos clientes.

   Ahora: Con razón la hora de los disfraces tuvo tanto éxito entre esos clientes.

238. `SAT_037_B100.json` · `33600`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): He really does look like Ivan, though.

   Antes: Sin embargo, realmente se parece a Ivan.

   Ahora: Sin embargo, realmente se parece a Iván.

239. `SAT_037_B100.json` · `33690`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): Home. Come to think of it, I don't have a home to go back to.

   Antes: Ven a pensar en ello, no tengo un hogar al que regresar.

   Ahora: Ahora que lo pienso, no tengo un hogar al que volver.

240. `SAT_037_B100.json` · `34185`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B100.

   Original (inglés): (You little...!)

   Antes: ¡Tú pequeño...!)

   Ahora: (¡Serás...!)

241. `SAT_037_B100.json` · `34439`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): I'll save our progress.

   Antes: Salvaré nuestro progreso.

   Ahora: Voy a guardar la partida.

242. `SAT_038_B110.json` · `6872`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): We're near Ivan Rodriguez's home.

   Antes: Estamos cerca de la casa de Ivan Rodríguez.

   Ahora: Estamos cerca de la casa de Iván Rodríguez.

243. `SAT_038_B110.json` · `7541`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): They seem to be homeless people, living from day to day. They're gathered around a fire.

   Antes: Parecen personas sin hogar, que viven de día en día.

   Ahora: Parecen personas sin hogar que viven al día. Están reunidas alrededor de una hoguera.

244. `SAT_038_B110.json` · `8951`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): About Ivan

   Antes: Sobre Ivan

   Ahora: Sobre Iván

245. `SAT_038_B110.json` · `8966`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Freeman (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B110.

   Original (inglés): Where does Ivan live?

   Antes: ¿Dónde vive Ivan?

   Ahora: ¿Dónde vive Iván?

246. `SAT_038_B110.json` · `9119`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Was it now...

   Antes: ¿Fue ahora...

   Ahora: Era eso...

247. `SAT_038_B110.json` · `9239`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Did you find Ivan?

   Antes: ¿Has encontrado a Ivan?

   Ahora: ¿Has encontrado a Iván?

248. `SAT_038_B110.json` · `9266`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): By the way, did you manage to see Ivan last time?

   Antes: Por cierto, ¿conseguiste ver a Ivan la última vez?

   Ahora: Por cierto, ¿conseguiste ver a Iván la última vez?

249. `SAT_038_B110.json` · `9379`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Freeman (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B110.

   Original (inglés): Can you tell me about a man named Ivan Rodriguez?

   Antes: ¿Puedes hablarme de un hombre llamado Ivan Rodríguez?

   Ahora: ¿Puedes hablarme de un hombre llamado Iván Rodríguez?

250. `SAT_038_B110.json` · `11103`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): No schedules, nothing tying me down. Every day is a blank page.

   Antes: No hay horarios, nada que me atare, cada día es una página en blanco.

   Ahora: Sin horarios ni ataduras. Cada día es una página en blanco.

251. `SAT_038_B110.json` · `11955`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): But Ivan is our main concern.

   Antes: Pero Ivan es nuestra principal preocupación.

   Ahora: Pero Iván es nuestra principal preocupación.

252. `SAT_038_B110.json` · `12182`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Find Ivan

   Antes: Buscar a Ivan

   Ahora: Buscar a Iván

253. `SAT_038_B110.json` · `12959`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Hmm? That's that idiot Ivan.

   Antes: Es ese idiota Ivan.

   Ahora: Es ese idiota Iván.

254. `SAT_038_B110.json` · `13029`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): No doubt about it. It's Ivan.

   Antes: No hay duda de ello, es Ivan.

   Ahora: No hay duda de ello, es Iván.

255. `SAT_038_B110.json` · `13095`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

256. `SAT_038_B110.json` · `13758`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Knock

   Antes: ¡Llamar a la puerta

   Ahora: Llamar a la puerta

257. `SAT_038_B110.json` · `13995`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): A man is looking out through it. Could that be Ivan?

   Antes: Un hombre está mirando por ella. ¿Podría ser Ivan?

   Ahora: Un hombre está mirando por ella. ¿Podría ser Iván?

258. `SAT_038_B110.json` · `14971`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Iván Rodríguez (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B110.

   Original (inglés): Ivan Rodriguez! JUNKER!

   Antes: ¡Ivan Rodríguez, JUNKER!

   Ahora: ¡Iván Rodríguez, JUNKER!

259. `SAT_038_B110.json` · `15293`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Iván Rodríguez (hombre) / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B110.

   Original (inglés): No doubt about it. This is Ivan Rodriguez's apartment.

   Antes: No cabe duda, este es el apartamento de Ivan Rodríguez.

   Ahora: No cabe duda, este es el apartamento de Iván Rodríguez.

260. `SAT_038_B110.json` · `15404`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Ivan

   Antes: Ivan

   Ahora: Iván

261. `SAT_038_B110.json` · `16909`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Still, I'll inject some nanomachines just to be safe.

   Antes: Aún así, inyectaré unas cuantas nanomáquinas por si acaso.

   Ahora: Aun así, inyectaré unas cuantas nanomáquinas por si acaso.

262. `SAT_038_B110.json` · `18013`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): This is Ivan's bathroom.

   Antes: Este es el baño de Ivan.

   Ahora: Este es el baño de Iván.

263. `SAT_038_B110.json` · `21287`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): It's the key to Gibson's desk in the Squad room.

   Antes: Es la llave del escritorio de Gibson en la sala de escuadrones.

   Ahora: Es la llave del escritorio de Gibson en la sala de agentes.

264. `SAT_038_B110.json` · `22005`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B110.

   Original (inglés): It really does look like Ivan.

   Antes: Realmente se parece a Ivan.

   Ahora: Realmente se parece a Iván.

265. `SAT_038_B110.json` · `22095`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B110.

   Original (inglés): Home, huh? Come to think of it, I don't have a home to go back to.

   Antes: Si lo pienso, no tengo un hogar al que volver.

   Ahora: Ahora que lo pienso, no tengo un hogar al que volver.

266. `SAT_039_B120.json` · `8929`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

267. `SAT_039_B120.json` · `8966`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): Quite a change from Ivan's place. The neighborhood seems safe too.

   Antes: Un cambio bastante grande respecto al piso de Ivan. El vecindario también parece seguro.

   Ahora: Un cambio bastante grande respecto al piso de Iván. El vecindario también parece seguro.

268. `SAT_039_B120.json` · `9077`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): Remember what happened with Ivan. Let's be very careful.

   Antes: Recuerden lo que pasó con Ivan. Tengamos mucho cuidado.

   Ahora: Recuerden lo que pasó con Iván. Tengamos mucho cuidado.

269. `SAT_039_B120.json` · `9212`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): Ivan wasn't home either.

   Antes: Ivan tampoco estaba en casa.

   Ahora: Iván tampoco estaba en casa.

270. `SAT_039_B120.json` · `9510`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): Let's try Ivan Rodriguez first.

   Antes: Intentemos primero con Ivan Rodríguez.

   Ahora: Intentemos primero con Iván Rodríguez.

271. `SAT_039_B120.json` · `9597`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Knock

   Antes: ¡Llamar a la puerta

   Ahora: Llamar a la puerta

272. `SAT_039_B120.json` · `13969`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Alibi

   Antes: ¿Coartada

   Ahora: Coartada

273. `SAT_039_B120.json` · `17314`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): There's no comparison with Ivan's bathroom.

   Antes: No hay comparación con el baño de Ivan.

   Ahora: No hay comparación con el baño de Iván.

274. `SAT_039_B120.json` · `19841`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): It's the key to Gibson's desk in the Squad room.

   Antes: Es la llave del escritorio de Gibson en la sala de escuadrones.

   Ahora: Es la llave del escritorio de Gibson en la sala de agentes.

275. `SAT_039_B120.json` · `20453`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): If it isn't Ivan...

   Antes: Si no es Ivan...

   Ahora: Si no es Iván...

276. `SAT_039_B120.json` · `20585`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): Home, huh? Come to think of it, I don't have a home to go back to.

   Antes: ¿Hogar, eh? Si lo pienso, no tengo un hogar al que volver.

   Ahora: ¿Hogar, eh? Ahora que lo pienso, no tengo un hogar al que volver.

277. `SAT_040_B130.json` · `741`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B130.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

278. `SAT_042_B150.json` · `13772`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B150.

   Original (inglés): Be careful, Gillian. Don't go examining people so carelessly!

   Antes: Tenga cuidado, Gillian, no vaya a examinar a la gente tan descuidadamente.

   Ahora: Ten cuidado, Gillian. No vayas por ahí examinando a la gente sin más.

279. `SAT_042_B150.json` · `15846`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Just investigate that place, Oleen Hospital.

   Antes: Sólo investigue ese lugar, el Hospital Oleen.

   Ahora: Limítate a investigar ese sitio, el Hospital Oleen.

280. `SAT_042_B150.json` · `17504`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): But the higher-ups seemed to have something in mind. They were unusually tight-lipped.

   Antes: Pero los superiores parecían tener algo en mente.

   Ahora: Pero los de arriba parecían tener algo entre manos. Estaban más reservados de lo normal.

281. `SAT_042_B150.json` · `19022`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Still, it's between you and your wife. I won't interfere.

   Antes: Aún así, es entre usted y su esposa.

   Ahora: Aun así, eso es cosa tuya y de tu mujer. No me meteré.

282. `SAT_042_B150.json` · `26704`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Probably a meeting about the Kyoto Summit.

   Antes: Probablemente una reunión sobre el Cumbre de Kioto.

   Ahora: Seguramente sea una reunión sobre la Cumbre de Kioto.

283. `SAT_042_B150.json` · `26809`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Preparations and meetings for the Kyoto Summit.

   Antes: Preparativos y reuniones para el Cumbre de Kioto.

   Ahora: Preparativos y reuniones para la Cumbre de Kioto.

284. `SAT_042_B150.json` · `27827`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Money can't make people happy.

   Antes: El dinero no puede hacer felices a la gente.

   Ahora: El dinero no puede hacer feliz a la gente.

285. `SAT_042_B150.json` · `31358`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Harry Benson (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): But isn't this Blaster the only weapon that can destroy Snatchers?

   Antes: Pero ¿no es este bláster el único arma que puede destruir a los Snatchers?

   Ahora: Pero ¿no es este bláster la única arma capaz de destruir a los Snatchers?

286. `SAT_042_B150.json` · `33802`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): I'm no good with kanji. Is it Chinese? Asking someone Chinese would be quickest.

   Antes: No soy bueno con kanji. ¿Es chino preguntar a alguien chino sería más rápido.

   Ahora: No se me dan bien los kanji. ¿Será chino? Lo más rápido sería preguntarle a alguien de China.

287. `SAT_042_B150.json` · `35444`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): I got his fountain pen when they handed out his things.

   Antes: Obtuve su pluma de tinta cuando repartieron sus cosas.

   Ahora: Me quedé con su pluma estilográfica cuando repartieron sus cosas.

288. `SAT_042_B150.json` · `35542`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): Maybe someday they'll have to clear my things out too.

   Antes: Tal vez algún día tendrán que limpiar mis cosas también.

   Ahora: Tal vez algún día les toque recoger mis cosas también.

289. `SAT_042_B150.json` · `35756`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

290. `SAT_042_B150.json` · `36510`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B150.

   Original (inglés): You're already registered as a JUNKER, Gillian. You can use it anytime.

   Antes: Ya estás registrada como JUNKER, Gillian. Puedes usarlo en cualquier momento.

   Ahora: Ya estás registrado como JUNKER, Gillian. Puedes usarlo cuando quieras.

291. `SAT_042_B150.json` · `36602`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): This is the Shooting range.

   Antes: Este es el campo de tiro.

   Ahora: Esta es la galería de tiro.

292. `SAT_042_B150.json` · `36905`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): JUNKER's Eye is on standby.

   Antes: JUNKER's Eye está en espera.

   Ahora: El JUNKER Eye está listo.

293. `SAT_042_B150.json` · `37327`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): It's best not to save in this room.

   Antes: Es mejor no ahorrar en esta habitación.

   Ahora: Es mejor no guardar la partida en esta sala.

294. `SAT_042_B150.json` · `37372`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Starting the Super Runner level training program.

   Antes: Comenzando el Nivel de Super agente de campo programa de formación.

   Ahora: Iniciando el programa de entrenamiento de nivel experto.

295. `SAT_042_B150.json` · `37582`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Let's raise JUNKER's Eye to the highest level.

   Antes: Levantemos el ojo de JUNKER al nivel más alto.

   Ahora: Subamos la dificultad del JUNKER Eye al nivel más alto.

296. `SAT_042_B150.json` · `37668`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): That's right. Super Runner class.

   Antes: Así es, la clase de Super agente de campo.

   Ahora: Así es. Nivel experto.

297. `SAT_042_B150.json` · `37716`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Let's raise JUNKER's Eye to the highest level again.

   Antes: Levantemos el ojo de JUNKER al nivel más alto de nuevo.

   Ahora: Volvamos a poner el JUNKER Eye al nivel más alto.

298. `SAT_042_B150.json` · `37969`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Let's raise JUNKER's Eye to Intermediate again.

   Antes: Levantemos el ojo de JUNKER a Intermedio de nuevo.

   Ahora: Volvamos a poner el JUNKER Eye en intermedio.

299. `SAT_042_B150.json` · `38138`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Let's raise the training level on JUNKER's Eye a little.

   Antes: Aumentemos un poco el nivel de entrenamiento en el ojo de JUNKER.

   Ahora: Subamos un poco la dificultad del JUNKER Eye.

300. `SAT_042_B150.json` · `38442`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): the accuracy of your shots, and the number of civilians hit.

   Antes: el precisión de tus disparos, y el número de civiles alcanzados.

   Ahora: la precisión de tus disparos y el número de civiles alcanzados.

301. `SAT_042_B150.json` · `38596`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Let's lower JUNKER's Eye to Beginner again.

   Antes: Bajemos el ojo de JUNKER a Principiante de nuevo.

   Ahora: Volvamos a poner el JUNKER Eye en principiante.

302. `SAT_042_B150.json` · `41001`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Hooray! A perfect score on Super Runner level!

   Antes: ¡Una puntuación perfecta en el nivel de Super agente de campo!

   Ahora: ¡Una puntuación perfecta en el nivel experto!

303. `SAT_042_B150.json` · `47910`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Even so...

   Antes: Aún así...

   Ahora: Aun así...

304. `SAT_042_B150.json` · `48497`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): You're a Runner. Poor shooting will get you killed.

   Antes: Eres un agente de campo, pobre tiroteo te matará.

   Ahora: Eres un agente de campo. Si no sabes disparar, no durarás mucho.

305. `SAT_043_B160.json` · `4803`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B160.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

306. `SAT_045_B180.json` · `11849`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Joven (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Is that so...

   Antes: ¿Es eso lo que...

   Ahora: Así que era eso...

307. `SAT_045_B180.json` · `12918`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): Now for the Super Ultra Quiz!

   Antes: ¡Ahora para el Super Ultra Quiz!

   Ahora: ¡Ahora viene el superconcurso!

308. `SAT_045_B180.json` · `13996`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): Instead of a fabulous prize, you've earned the right to enter the Super Ultra Quiz!

   Antes: ¡En lugar de un fabuloso premio, te has ganado el derecho de entrar en el Super Ultra Quiz!

   Ahora: ¡En lugar de un fabuloso premio, te has ganado el derecho a participar en el superconcurso!

309. `SAT_045_B180.json` · `17501`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): Oh, what a talented tongue!

   Antes: Oh, qué talentoso lenguaje!

   Ahora: ¡Vaya lengua tan hábil!

310. `SAT_045_B180.json` · `20496`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Contestador / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Grr! (What's so advanced about it?! Metal?)

   Antes: ¿Qué hay de tan avanzado? ¿Metal?)

   Ahora: (¿Qué tiene eso de avanzado? ¿Metal?)

311. `SAT_045_B180.json` · `32508`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Koshiki (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Oh, is that so....

   Antes: Oh, ¿es eso lo que...

   Ahora: Ah, ya veo...

312. `SAT_045_B180.json` · `34601`

   Habla / emisor: Skios (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Snatchers, eh. Leave anything on Snatchers to me!

   Antes: ¡Deja todo lo de los Snatchers a mí!

   Ahora: ¿Snatchers? ¡Déjame a mí todo lo relacionado con los Snatchers!

313. `SAT_045_B180.json` · `35518`

   Habla / emisor: Skios (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Ivan Rodriguez looks clean. Just a drug pusher.

   Antes: Ivan Rodríguez parece limpio, solo un traficante de drogas.

   Ahora: Iván Rodríguez parece limpio, solo un traficante de drogas.

314. `SAT_045_B180.json` · `35577`

   Habla / emisor: Skios (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Ivan Rodriguez, Freddy Nielsen, one of those two is suspect.

   Antes: Ivan Rodríguez, Freddy Nielsen, uno de esos dos es sospechoso.

   Ahora: Iván Rodríguez, Freddy Nielsen, uno de esos dos es sospechoso.

315. `SAT_045_B180.json` · `35937`

   Habla / emisor: Skios (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Don't mention it. Anything on Snatchers, leave it to me.

   Antes: No lo menciones, si hay algo sobre Snatchers, déjalo a mí.

   Ahora: No hay de qué. Déjame a mí todo lo relacionado con los Snatchers.

316. `SAT_045_B180.json` · `36006`

   Habla / emisor: Tsunashima (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Thanks for buying Snatcher for the Saturn. Buy the next one too.

   Antes: Gracias por comprar a Snatcher para Saturn. Compra también el siguiente.

   Ahora: Gracias por comprar Snatcher para Saturn. Compra también el próximo.

317. `SAT_045_B180.json` · `38652`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Apparently the train fare home is too much of a waste.

   Antes: Aparentemente, el precio del tren de vuelta a casa es un desperdicio demasiado grande.

   Ahora: Por lo visto, le parece un despilfarro pagar el tren de vuelta a casa.

318. `SAT_045_B180.json` · `39460`

   Habla / emisor: Autor del diario de desarrollo; no identificado por nombre.

   Se dirige a: Lector del diario; no es una conversación.

   Contexto: Texto del diario accesible por el videoteléfono.

   Original (inglés): dev diary fair

   Antes:  Feria de diarios de desarrollo.

   Ahora: Diario de desarrollo. Despejado.

319. `SAT_045_B180.json` · `39590`

   Habla / emisor: Autor del diario de desarrollo; no identificado por nombre.

   Se dirige a: Lector del diario; no es una conversación.

   Contexto: Texto del diario accesible por el videoteléfono.

   Original (inglés): dev diary rain

   Antes:  dev diario lluvia

   Ahora: Diario de desarrollo. Lluvia.

320. `SAT_045_B180.json` · `40007`

   Habla / emisor: Autor del diario de desarrollo; no identificado por nombre.

   Se dirige a: Lector del diario; no es una conversación.

   Contexto: Texto del diario accesible por el videoteléfono.

   Original (inglés): today: a mailing list meetup. seeing people far more into it than me was a bit of a relief.

   Antes:  hoy: una reunión de lista de correo. ver a la gente mucho más interesada que yo fue un alivio

   Ahora: Hoy: una reunión de la lista de correo. Me alivió ver a gente aún más entusiasmada que yo.

321. `SAT_045_B180.json` · `40104`

   Habla / emisor: Autor del diario de desarrollo; no identificado por nombre.

   Se dirige a: Lector del diario; no es una conversación.

   Contexto: Texto del diario accesible por el videoteléfono.

   Original (inglés): caught a cold. must pass it on fast to shake it.

   Antes:  tengo un resfriado. Tengo que pasármelo rápido para sacudirlo

   Ahora: Me he resfriado. Tengo que pegárselo a alguien cuanto antes para quitármelo de encima.

322. `SAT_045_B180.json` · `40574`

   Habla / emisor: Koike (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): I'm 'out'. Sorry.

   Antes: estoy fuera. lo siento

   Ahora: Estoy fuera. Lo siento.

323. `SAT_046_B190.json` · `7240`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): I'll save our progress so far.

   Antes: Voy a guardar el progreso hasta ahora.

   Ahora: Voy a guardar la partida.

324. `SAT_047_B1A0.json` · `7662`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): I'll save our progress so far.

   Antes: Voy a guardar nuestro progreso hasta ahora.

   Ahora: Voy a guardar la partida.

325. `SAT_047_B1A0.json` · `8663`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): Snow Cedar?

   Antes: Cedro de las nieves?

   Ahora: ¿Cedro de las nieves?

326. `SAT_047_B1A0.json` · `9872`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): I can predict the owner is someone who takes a good deal of care over how she dresses. Underwear is a woman's ultimate weapon, you see.

   Antes: Puedo deducir que su dueño es alguien que se preocupa mucho por cómo se viste. La ropa interior es el arma definitiva de una mujer, ya sabes.

   Ahora: Su dueña debe de cuidar mucho su forma de vestir. La ropa interior es el arma definitiva de una mujer, ya sabes.

327. `SAT_047_B1A0.json` · `9957`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): This kind is often worn by wealthy women or women in professions such as modeling.

   Antes: Este tipo suele usarse por mujeres adineradas o en profesiones como la modelaje.

   Ahora: Este tipo suelen llevarlo mujeres adineradas o que trabajan como modelos.

328. `SAT_047_B1A0.json` · `12268`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): The candy from before! I love this kind.

   Antes: ¡Los dulces de antes! Me encantan este tipo.

   Ahora: ¡Los caramelos de antes! Me encantan los de este tipo.

329. `SAT_047_B1A0.json` · `12828`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): What? I'm hot from the shower. Can't I stay like this?

   Antes: Estoy caliente de la ducha. ¿No puedo quedarme así?

   Ahora: Tengo calor por la ducha. ¿No puedo quedarme así?

330. `SAT_047_B1A0.json` · `15741`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): 'QUEEN'? Understood.

   Antes: "QUEEN"¿Entendido?

   Ahora: ¿"QUEEN"? Entendido.

331. `SAT_047_B1A0.json` · `16610`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1A0.

   Original (inglés): ...Come to think of it, wasn't there a song like that, way back when?

   Antes: ...Ven a pensar en ello, ¿no había una canción como esa, hace mucho tiempo?

   Ahora: Ahora que lo pienso, ¿no había una canción así hace mucho tiempo?

332. `SAT_047_B1A0.json` · `16729`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1A0.

   Original (inglés): Was it now...

   Antes: ¿Fue ahora...

   Ahora: Era eso...

333. `SAT_047_B1A0.json` · `17223`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): King, is it...

   Antes: Rey, ¿es que es...

   Ahora: Un rey, entonces...

334. `SAT_047_B1A0.json` · `17249`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): Rook, is it...

   Antes: Rook, ¿es que es...

   Ahora: Una torre, entonces...

335. `SAT_047_B1A0.json` · `17275`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): Knight, is it...

   Antes: Caballero, ¿es que...

   Ahora: Un caballo, entonces...

336. `SAT_047_B1A0.json` · `18074`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): Maybe it's a clue to that hospital. It's odd that Father would go around carrying a chess piece he treasured.

   Antes: Es extraño que papá llevara por ahí una pieza de ajedrez que apreciaba.

   Ahora: Quizá sea una pista sobre ese hospital. Es raro que papá llevara encima una pieza de ajedrez que apreciaba tanto.

337. `SAT_047_B1A0.json` · `18501`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): You're looking at that weird spot again!! I bet you're thinking dirty thoughts!!

   Antes: ¡Estás mirando de nuevo a ese sitio raro!! Apuesto a que estás pensando cosas feas!!

   Ahora: ¡Otra vez estás mirando ahí! ¡Seguro que estás pensando guarradas!

338. `SAT_047_B1A0.json` · `18942`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): Come to think of it, the neon at that pachinko parlor in Altamira was broken and spelled out something naughty, didn't it?

   Antes: Ven a pensar en ello, el neón en ese salón de pachinko en Altamira se rompió y deletreó algo travieso, ¿no?

   Ahora: Ahora que lo pienso, el letrero del salón de pachinko de Altamira estaba averiado y se leía una guarrada, ¿no?

339. `SAT_047_B1A0.json` · `21044`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): Matches from 'Outer Heaven'. Probably a freebie they give their regulars.

   Antes: Los partidos de "Outer Heaven". Probablemente un regalo gratis que dan a sus clientes habituales.

   Ahora: Cerillas del Outer Heaven. Seguramente las regalan a sus clientes habituales.

340. `SAT_048_B1B0.json` · `4917`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): I'll save our progress so far.

   Antes: Salvaré nuestro progreso hasta ahora.

   Ahora: Voy a guardar la partida.

341. `SAT_048_B1B0.json` · `5271`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): Huh? Everyone's holding a small animal.

   Antes: ¿Huh? Todo el mundo tiene un pequeño animal.

   Ahora: ¿Eh? Todos llevan un animalito.

342. `SAT_048_B1B0.json` · `5530`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): It's a High-Capacity Parrot, bred to remember more words.

   Antes: Es una Papagayo de gran capacidad, criado para recordar más palabras.

   Ahora: Es un loro de gran memoria, criado para aprender más palabras.

343. `SAT_049_B1C0.json` · `3712`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1C0.

   Original (inglés): Go ahead. Open it!

   Antes: Vamos, abrílo.

   Ahora: Vamos, ábrelo.

344. `SAT_049_B1C0.json` · `5161`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1C0.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

345. `SAT_050_B1D0.json` · `5288`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Pregonero (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1D0.

   Original (inglés): This is a pain. Let's just pull his mask off.

   Antes: Esto es un dolor, solo quitémosle la máscara.

   Ahora: Qué pesadez. Quitémosle la máscara y acabemos con esto.

346. `SAT_050_B1D0.json` · `5896`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pregonero (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1D0.

   Original (inglés): It's all right. I'll guarantee your safety. There's nothing to worry about. Tell me who you are!

   Antes: Está bien, te garantizo tu seguridad. No hay nada de qué preocuparte.

   Ahora: Tranquilo, te garantizo que no te pasará nada. ¡Dime quién eres!

347. `SAT_050_B1D0.json` · `7128`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

348. `SAT_050_B1D0.json` · `11480`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): Replace the Chinese symbols with standard ones, and you get BENSON.

   Antes: Reemplaza los símbolos chinos por los estándar, y obtienes BENSON.

   Ahora: Sustituye los símbolos chinos por los habituales y obtendrás BENSON.

349. `SAT_051_B1E0.json` · `9751`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

350. `SAT_051_B1E0.json` · `10803`

   Habla / emisor: Randam Hajile (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): I see. A clever cover.

   Antes: Ya veo, una disfraz inteligente.

   Ahora: Ya veo. Una tapadera ingeniosa.

351. `SAT_051_B1E0.json` · `13485`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Randam Hajile (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1E0.

   Original (inglés): I see. Still, something's bothering me.

   Antes: Aún así, algo me molesta.

   Ahora: Aun así, algo me molesta.

352. `SAT_051_B1E0.json` · `14555`

   Habla / emisor: Randam Hajile (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): Come on! Show yourselves! I'm getting bored.

   Antes: Vamos, muéstranse, me estoy aburriendo.

   Ahora: ¡Vamos, salid! Me estoy aburriendo.

353. `SAT_051_B1E0.json` · `16139`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1E0.

   Original (inglés): I see. "Face to face." There could be a connection. Let's check.

   Antes: Ya veo. "Cara a cara". Podría haber una conexión. Vamos a comprobarlo.

   Ahora: Ya veo. "Face to Face". Podría tener relación. Vamos a comprobarlo.

354. `SAT_051_B1E0.json` · `18056`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Randam Hajile (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1E0.

   Original (inglés): Because they don't need lights?

   Antes: ¿Porque no necesitan luces?

   Ahora: ¿Porque no necesitan luz?

355. `SAT_051_B1E0.json` · `18220`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Randam Hajile (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1E0.

   Original (inglés): Because they don't need lights?

   Antes: ¿Porque no necesitan luces?

   Ahora: ¿Porque no necesitan luz?

356. `SAT_051_B1E0.json` · `19222`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1E0.

   Original (inglés): Another fly? Or another mosquito?

   Antes: ¿Otra mosca o otro mosquito?

   Ahora: ¿Otra mosca? ¿O quizá otro mosquito?

357. `SAT_051_B1E0.json` · `21426`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): All right. Rock, paper, scissors!

   Antes: ¡Roca, papel, tijeras!

   Ahora: ¡Piedra, papel o tijera!

358. `SAT_052_B1F0.json` · `3685`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1F0.

   Original (inglés): Why didn't you bring the tools, idiot?!

   Antes: ¿Por qué no trajo las herramientas, ? ¡Qué idiota!

   Ahora: ¿Por qué no has traído las herramientas, idiota?

359. `SAT_052_B1F0.json` · `3736`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B1F0.

   Original (inglés): Takes one to know one! You're the idiot, Gillian!

   Antes: ¡Se necesita uno para conocer uno! ¡Idiota, Gillian!

   Ahora: ¡Mira quién habla! ¡El idiota eres tú, Gillian!

360. `SAT_053_B200.json` · `5371`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): It's polished clean. Quite a difference from the corridor upstairs.

   Antes: Está pulido limpio, muy distinto del pasillo de arriba.

   Ahora: Está reluciente. Qué diferencia con el pasillo de arriba.

361. `SAT_053_B200.json` · `6428`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Randam Hajile (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B200.

   Original (inglés): If there was one in the operating room, could there be others?

   Antes: Si había uno en la sala de operaciones, ¿podrían haber otros?

   Ahora: Si había uno en el quirófano, ¿podría haber más?

362. `SAT_053_B200.json` · `6861`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

363. `SAT_053_B200.json` · `7458`

   Habla / emisor: Randam Hajile (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): Be ready to draw your Blaster.

   Antes: Prepárese para sacar su bláster.

   Ahora: Prepárate para sacar el bláster.

364. `SAT_053_B200.json` · `9672`

   Habla / emisor: Randam Hajile (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): Shoot! Aim for the head!

   Antes: ¡Tira hacia la cabeza!

   Ahora: ¡Dispara! ¡Apunta a la cabeza!

365. `SAT_053_B200.json` · `10489`

   Habla / emisor: Randam Hajile (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): That thing was tough. If there were tens of thousands of them, Earth would be finished.

   Antes: Si hubieran decenas de miles, la Tierra estaría acabada.

   Ahora: Era duro de pelar. Si hubiera decenas de miles, la Tierra estaría acabada.

366. `SAT_053_B200.json` · `15564`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B200.

   Original (inglés): Metal, reconstruct the bodies.

   Antes: El metal, reconstruye los cuerpos.

   Ahora: Metal, reconstruye los cuerpos.

367. `SAT_055_B220.json` · `11129`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): I'll save your progress now.

   Antes: Guardo tu progreso ahora.

   Ahora: Voy a guardar la partida.

368. `SAT_055_B220.json` · `11166`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): It's a bit dark, but I'll save your progress now.

   Antes: Es un poco oscuro, pero ahora voy a salvar tu progreso.

   Ahora: Está algo oscuro, pero voy a guardar la partida.

369. `SAT_055_B220.json` · `12515`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B220.

   Original (inglés): Good thing we checked. If they'd caught us by surprise, I wouldn't even have had time to draw my Blaster.

   Antes: Bien que comprobamos. Si nos hubieran sorprendido, ni siquiera habría tenido tiempo de sacar el bláster.

   Ahora: Menos mal que lo comprobamos. Si nos hubieran sorprendido, no habría tenido ni tiempo de sacar el bláster.

370. `SAT_055_B220.json` · `15016`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): But it may interfere with my save function.

   Antes: Pero puede interferir con mi función de salvamento.

   Ahora: Pero puede interferir con mi función de guardado.

371. `SAT_055_B220.json` · `15067`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): I'll activate shielding as a precaution, so save now.

   Antes: Voy a activar el escudo como precaución, así que ahorra ahora.

   Ahora: Activaré el blindaje por precaución, así que guarda ahora.

372. `SAT_055_B220.json` · `19364`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B220.

   Original (inglés): Damn Snatchers! What a nasty trap!

   Antes: ¡Malditos Snatchers! ¿Qué trampa más desagradable!

   Ahora: ¡Malditos Snatchers! ¡Qué trampa tan retorcida!

373. `SAT_055_B220.json` · `28521`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B220.

   Original (inglés): Leave it to me!

   Antes: ¡Deje esto a mí!

   Ahora: ¡Déjamelo a mí!

374. `SAT_055_B220.json` · `31379`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): I'll remove the shielding from the save function.

   Antes: Retiraré el escudo de la función de salvamento.

   Ahora: Retiraré el escudo de la función de guardado.

375. `SAT_055_B220.json` · `34795`

   Habla / emisor: Conductor (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): Don't joke around. This is a taxi with a human driver. You can't really be going there.

   Antes: Esto es un taxi con un conductor humano.

   Ahora: No bromee. Este taxi tiene conductor humano. ¿De verdad quiere que lo lleve ahí?

376. `SAT_056_B230.json` · `7816`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B230.

   Original (inglés): I'll save our progress so far.

   Antes: Voy a guardar nuestro progreso hasta ahora.

   Ahora: Voy a guardar la partida.

377. `SAT_056_B230.json` · `9582`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B230.

   Original (inglés): This is the shooting range.

   Antes: Este es el campo de tiro.

   Ahora: Esta es la galería de tiro.

378. `SAT_056_B230.json` · `9667`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B230.

   Original (inglés): Any movement in the shooting range?

   Antes: ¿Algún movimiento en el campo de tiro?

   Ahora: ¿Algún movimiento en la galería de tiro?

379. `SAT_056_B230.json` · `11778`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B230.

   Original (inglés): I'll save our progress so far.

   Antes: Voy a guardar nuestro progreso hasta ahora.

   Ahora: Voy a guardar la partida.

380. `SAT_057_B240.json` · `5695`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B240.

   Original (inglés): Correct. They traveled through the underground tunnels of the abandoned Tube Liner.

   Antes: Correcto, viajaron a través del túneles subterráneos de la línea de tubo abandonada.

   Ahora: Exacto. Viajaban por los túneles subterráneos del antiguo tren tubular.

381. `SAT_058_B250.json` · `5495`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): I'll save our progress so far.

   Antes: Voy a guardar nuestro progreso hasta ahora.

   Ahora: Voy a guardar la partida.

382. `SAT_058_B250.json` · `6602`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B250.

   Original (inglés): Gillian, the Snow Cedar level here is too high to save.

   Antes: Gillian, el nivel de cedro de las nieves aquí es demasiado alto para salvar.

   Ahora: Gillian, hay demasiado polen de cedro de las nieves para guardar la partida.

383. `SAT_058_B250.json` · `7329`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B250.

   Original (inglés): Isn't that Randam?

   Antes: ¿No es así? Randam?

   Ahora: ¿No es ese Randam?

384. `SAT_058_B250.json` · `8406`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B250.

   Original (inglés): Leave it to me!

   Antes: ¡Deje esto a mí!

   Ahora: ¡Déjamelo a mí!

385. `SAT_058_B250.json` · `8775`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): There must be hundreds. They go all the way to the back.

   Antes: Deben de haber cientos. Llegan hasta el fondo.

   Ahora: Debe de haber cientos. Llegan hasta el fondo.

386. `SAT_058_B250.json` · `9909`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B250.

   Original (inglés): The Siberian expedition?

   Antes: El Expedición en Siberia?

   Ahora: ¿La expedición siberiana?

387. `subs_B020.json` · `B020_028d`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): a Snatcher posing as a European female with type O negative blood.

   Antes: a Snatcher posando como una hembra europea con sangre negativa tipo O.

   Ahora: un Snatcher que suplantaba a una europea con sangre del grupo O negativo.

388. `subs_B060.json` · `B060_f4_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Metal?

   Antes: ¿El metal?

   Ahora: ¿Metal?

389. `subs_B070.json` · `B070_f4_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Metal?

   Antes: ¿El metal?

   Ahora: ¿Metal?

390. `subs_B080.json` · `B080_f4_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Metal?

   Antes: ¿El metal?

   Ahora: ¿Metal?

391. `subs_B080.json` · `B080_1_02`

   Habla / emisor: Harry Benson (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I thought you were more capable than this. What good was the backup?

   Antes: Creí que eras más capaz de esto. ¿A qué sirvió el respaldo?

   Ahora: Creía que eras más competente. ¿De qué sirvieron los refuerzos?

392. `subs_B0D0.json` · `B0D0_1022`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Let's join the line.

   Antes: Juntémonos a la cola.

   Ahora: Pongámonos a la cola.

393. `subs_B110.json` · `B110_000c`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): We need evidence that Ivan is a Snatcher.

   Antes: Necesitamos pruebas de que Ivan es un Snatcher.

   Ahora: Necesitamos pruebas de que Iván es un Snatcher.

394. `subs_B110.json` · `B110_000d`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): The shooting just now counts as self-defense, but...

   Antes: El tiroteo ahora cuenta como defensa propia, pero...

   Ahora: Lo de antes se considera defensa propia, pero...

395. `subs_B110.json` · `B110_f2_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): So Ivan's just a drug dealer. That's what he was hiding.

   Antes: Así que Ivan es un traficante de drogas. Eso es lo que ocultaba.

   Ahora: Así que Iván es un traficante de drogas. Eso es lo que ocultaba.

396. `subs_B110.json` · `B110_f3_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Ivan was using tanning oil, not sunscreen, when he went aero-surfing.

   Antes: Ivan estaba usando aceite bronceador, no protector solar, cuando practicaba surf aéreo.

   Ahora: Iván estaba usando aceite bronceador, no protector solar, cuando practicaba surf aéreo.

397. `subs_B110.json` · `B110_f6_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It seems Ivan isn't a Snatcher.

   Antes: Parece que Ivan no es un Snatcher.

   Ahora: Parece que Iván no es un Snatcher.

398. `subs_B110.json` · `B110_f8_0`

   Habla / emisor: Iván Rodríguez (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I'm just a dealer. I only handle Liquid Sky. Give me a break.

   Antes: Sólo soy un traficante, solo manejo Liquid Sky.

   Ahora: Solo soy un traficante. Vendo Liquid Sky y nada más. ¡Déjame en paz!

399. `subs_B110.json` · `B110_f10_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Gillian, Ivan's skin is normal. With that tan and no melanoma, he's in the clear.

   Antes: Gillian, la piel de Ivan es normal. Con ese bronceado y sin melanoma, está limpio.

   Ahora: Gillian, la piel de Iván es normal. Con ese bronceado y sin melanoma, está limpio.

400. `subs_B110.json` · `B110_f11_0c`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): the Human Rights Protection Ordinance on Snatchers, I will now scan Ivan.

   Antes: la Ordenanza de Protección de Derechos Humanos ante los Snatchers, ahora voy a escanear a Ivan.

   Ahora: la Ordenanza de Protección de Derechos Humanos ante los Snatchers, ahora voy a escanear a Iván.

401. `subs_B110.json` · `B110_f12_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): The scan is complete. Ivan Rodriguez is entirely Homo sapiens.

   Antes: El escaneo está completo. Ivan Rodríguez es completamente Homo sapiens.

   Ahora: El escaneo está completo. Iván Rodríguez es completamente Homo sapiens.

402. `subs_B110.json` · `B110_f18_0`

   Habla / emisor: Iván Rodríguez (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): They're only drugs! Even kids have them!

   Antes: |Sólo son drogas. ¡Incluso los niños las tienen!

   Ahora: ¡Solo son drogas! ¡Hasta los niños las toman!

403. `subs_B110.json` · `B110_f19_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): So Ivan Rodriguez wasn't a Snatcher at all.

   Antes: |Así que Ivan Rodríguez no era un Snatcher en absoluto.

   Ahora: Así que Iván Rodríguez no era un Snatcher.

404. `subs_B110.json` · `B110_f20_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Unlucky for him. His face just happened to match. That leaves Freddy Nielsen.

   Antes: |Mala suerte para él. Su cara simplemente coincidió. Eso deja a Freddy Nielsen.

   Ahora: Mala suerte. Solo se parecía al retrato robot. Nos queda Freddy Nielsen.

405. `subs_B110.json` · `B110_c4f22`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Ow!

   Antes: |¡Ay!

   Ahora: ¡Ay!

406. `subs_B140.json` · `B140_f3_00d`

   Habla / emisor: Narración o voz sin identificar en los metadatos.

   Se dirige a: Jugador o audiencia; sin destinatario individual confirmado.

   Contexto: Subtítulo; se han unido sus tarjetas para leer la frase completa.

   Original (inglés): Two men matched and became suspects: Ivan Rodriguez and Freddy Nielsen.

   Antes: Dos hombres coincidieron y se convirtieron en sospechosos: Ivan Rodríguez y Freddy Nielsen.

   Ahora: Dos hombres coincidieron y se convirtieron en sospechosos: Iván Rodríguez y Freddy Nielsen.

407. `subs_B140.json` · `B140_f3_00e`

   Habla / emisor: Narración o voz sin identificar en los metadatos.

   Se dirige a: Jugador o audiencia; sin destinatario individual confirmado.

   Contexto: Subtítulo; se han unido sus tarjetas para leer la frase completa.

   Original (inglés): Ivan was cleared.

   Antes: Ivan fue liberado.

   Ahora: Iván fue liberado.

408. `subs_B140.json` · `B140_f3_00j`

   Habla / emisor: Narración o voz sin identificar en los metadatos.

   Se dirige a: Jugador o audiencia; sin destinatario individual confirmado.

   Contexto: Subtítulo; se han unido sus tarjetas para leer la frase completa.

   Original (inglés): His wife, Lisa Nielsen, was exposed as a Snatcher and eliminated.

   Antes: Su esposa, Lisa Nielsen, fue expuesta como un Snatcher y eliminada.

   Ahora: Se descubrió que su esposa, Lisa Nielsen, era un Snatcher y fue eliminada.

409. `subs_B150.json` · `B150_f25_0`

   Habla / emisor: Harry Benson (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Hold your horses. I'll play it now. Watch the monitor.

   Antes: Espérame, voy a reproducirlo ahora. Observa el monitor.

   Ahora: Calma. Voy a reproducirlo. Mira el monitor.

410. `subs_B170.json` · `B170_f21_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Gillian, hurry!

   Antes: Gillian, apúrate!

   Ahora: ¡Gillian, date prisa!

411. `subs_B190.json` · `B190_c4f52_0`

   Habla / emisor: Vendedor de comida (Cook) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Seats open! Come on in! Welcome!

   Antes: ¡Los asientos están abiertos! Vamos, entra. Bienvenido.

   Ahora: ¡Hay sitio! ¡Adelante! ¡Bienvenido!

412. `subs_B190.json` · `B190_c4f62_0b`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Come on, hurry. Come on.

   Antes: Vamos, déjame ir.

   Ahora: Vamos, date prisa. Venga.

413. `subs_B1A0.json` · `B1A0_f34_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Huh? The light's on in my apartment. That's odd.

   Antes: Huh? La luz está encendida en mi apartamento. Eso es raro.

   Ahora: ¿Eh? Hay luz en mi apartamento. Qué raro.

414. `subs_B1A0.json` · `B1A0_c5f59_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) / Catherine Gibson (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Why, you...! Well, I'm glad Catherine's safe.

   Antes: ¿Por qué tú...! Bien, me alegro de que Catherine esté a salvo.

   Ahora: ¡Pero serás...! Bueno, me alegro de que Catherine esté a salvo.

415. `subs_B1A0.json` · `B1A0_c5f64_0`

   Habla / emisor: Catherine Gibson (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I'm a JUNKER's daughter, you know. Picking a lock is child's play.

   Antes: Soy hija de un JUNKER, escoger una cerradura es un juego infantil.

   Ahora: Soy hija de un JUNKER. Forzar una cerradura es un juego de niños.

416. `subs_B1A0.json` · `B1A0_c5f65_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Catherine Gibson (mujer) / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I see. You didn't even trip the sensors. You've got a bright future.

   Antes: Ya veo, ni siquiera has desactivado los sensores, tienes un futuro brillante.

   Ahora: Ya veo. Ni siquiera has activado los sensores. Tienes un futuro prometedor.

417. `subs_B1D0.json` · `B1D0_c5f83_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Napoleón (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Still, I feel cheated.

   Antes: Aún así, me siento engañado.

   Ahora: Aun así, me siento engañado.

418. `subs_B1D0.json` · `B1D0_f19_0`

   Habla / emisor: Napoleón (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): See you, JUNKER. Today's information is on me. Take care, Gillian.

   Antes: Hasta luego, JUNKER. La información de hoy es mía. Tenga cuidado, Gillian.

   Ahora: Hasta luego, JUNKER. La información de hoy es gratis. Cuídate, Gillian.

419. `subs_B1D0.json` · `B1D0_f21_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Napoleón (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): You take care too, Napoleon. Dead men don't sneeze.

   Antes: Tenga cuidado, Napoleón. Los muertos no estornudan.

   Ahora: Cuídate tú también, Napoleón. Los muertos no estornudan.

420. `subs_B1E0.json` · `B1E0_f52_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Unusual Chinese characters? Or a code? It's definitely part of a medical record.

   Antes: Caracteres chinos inusuales o un código? Es parte de un registro médico.

   Ahora: ¿Chino raro o una clave? Es de un historial médico.

421. `subs_B1E0.json` · `B1E0_f56_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): A Snatcher inside JUNKER? I'd rather not think about it.

   Antes: Un Snatcher dentro de JUNKER? Prefiero no pensar en eso.

   Ahora: ¿Un Snatcher en JUNKER? Prefiero no pensarlo.

422. `subs_B1E0.json` · `B1E0_f68_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Leave it to me. I'm prepared for anything at times like this.

   Antes: Dejé esto a mí, estoy preparado para cualquier cosa en momentos como estos.

   Ahora: Déjamelo a mí. Estoy preparado para lo que sea en momentos así.

423. `subs_B1E0.json` · `B1E0_f69_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): All right, a fair match. No cheating!

   Antes: Muy bien, un partido justo. Sin engaños.

   Ahora: De acuerdo, pero sin trampas.

424. `subs_B1E0.json` · `B1E0_f72_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): All right. Rock, paper, scissors!

   Antes: ¡Roca, papel, tijeras!

   Ahora: ¡Piedra, papel o tijera!

425. `subs_B1E0.json` · `B1E0_f77_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Once more, a fair match! Rock, paper, scissors!

   Antes: ¡Una vez más, un partido justo! Roca, papel, tijeras.

   Ahora: ¡Otra vez, pero sin trampas! ¡Piedra, papel o tijera!

426. `subs_B1F0.json` · `B1F0_f30_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Metal! Check the brakes! Hurry!

   Antes: ¡Métal, revisa los frenos! ¡Rápido!

   Ahora: ¡Metal, comprueba los frenos! ¡Rápido!

427. `subs_B1F0.json` · `B1F0_r_00`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): To hell with it! Metal, put your feet out on my signal!

   Antes: ¡A la mierda! ¡Métal, pon los pies en mi señal!

   Ahora: ¡A la mierda! ¡Metal, saca los pies cuando te dé la señal!

428. `subs_B1F0.json` · `B1F0_r_20`

   Habla / emisor: Randam Hajile (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): All right, Gillian! Your turn! Hold your course!

   Antes: ¡Está bien, Gillian, es tu turno. ¡Mantén el rumbo!

   Ahora: ¡Bien, Gillian! ¡Te toca! ¡Mantén el rumbo!

429. `subs_B200.json` · `B200_c7f14_0`

   Habla / emisor: Randam Hajile (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Human or Snatcher? Human weakness leads to mistakes.

   Antes: Humano o Snatcher? La debilidad humana conduce a errores.

   Ahora: ¿Humano o Snatcher? La debilidad humana nos lleva a cometer errores.

430. `subs_B210.json` · `B200_r_43`

   Habla / emisor: Chin Shu Ho (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Our goal is to snatch the world's VIPs.

   Antes: Nuestro objetivo es arrebatar a los VIP del mundo.

   Ahora: Nuestro objetivo es suplantar a los mandatarios del mundo.

431. `subs_B220.json` · `B220_c8f10c`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): To enter or leave, he'd drain all the water into a separate tank.

   Antes: Para entrar o salir, drenaba todo el agua a un tanque separado.

   Ahora: Para entrar o salir, vaciaba toda el agua en otro depósito.

432. `subs_B230.json` · `B230_a_06c`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Now we will begin the second phase. For that, we need Dr. Lorraine's help.

   Antes: Ahora comenzaremos la segunda fase. Para eso necesitamos la ayuda del doctor Lorraine.

   Ahora: Ahora iniciaremos la segunda fase. Para eso necesitamos la ayuda de la doctora Lorraine.

433. `subs_B230.json` · `B230_j_23b`

   Habla / emisor: Elijah Madnar (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): At our Kremlin. Until then, behave yourself, Dr. Seed.

   Antes: En nuestro Kremlin. Hasta entonces, se comporte bien, doctor Seed.

   Ahora: En nuestro Kremlin. Hasta entonces, compórtese, doctor Seed.

434. `subs_B240.json` · `B240_c9f8b`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): from the Siberian neutral zone by the seventeenth Siberian expedition.

   Antes: de la zona neutral siberiana por la décimo séptima expedición siberiana.

   Ahora: de la zona neutral de Siberia por la decimoséptima expedición siberiana.

435. `subs_B240.json` · `B240_c9f52`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It hasn't snowed in Neo Kobe for years.

   Antes: No ha neado en Neo Kobe desde hace años.

   Ahora: Hace años que no nieva en Neo Kobe.

436. `subs_B260.json` · `B260_c13f3d`

   Habla / emisor: Elijah Madnar (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): We would wake automatically when Lucifer Alpha became harmless.

   Antes: Nos despertaríamos automáticamente cuando Lucifer Alpha se convirtiera en inofensivo.

   Ahora: Nos despertaríamos automáticamente cuando Lucifer Alfa dejara de ser peligroso.

437. `subs_B260.json` · `B260_c14f30b`

   Habla / emisor: Elijah Madnar (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Supply them once, and there's no need

   Antes: Suplímelos una vez, y no habrá necesidad

   Ahora: Basta con que me las proporciones una vez y no hará falta

438. `subs_B260.json` · `B260_c13f34`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Jamie Seed / Lorraine (mujer) / Elijah Madnar (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Lucifer Alpha.

   Antes: Lucifer Alpha.

   Ahora: Lucifer Alfa.

439. `subs_B260.json` · `B260_f18_0`

   Habla / emisor: Elijah Madnar (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): You insolent robot!

   Antes: ¡Tú insolente robot!

   Ahora: ¡Robot insolente!

440. `names.json` · `26`

   Habla / emisor: Rótulo de Iván Rodríguez (hombre); no es un diálogo.

   Se dirige a: Jugador.

   Contexto: Nombre mostrado sobre la ventana de texto.

   Original (inglés): Ivan

   Antes: Ivan

   Ahora: Iván


## Registro de la auditoría de omisiones y contexto

El original procede del guion inglés de Saturn (`ea70e9b`). «Antes» es la beta 5 previa a esta auditoría. Cada cambio puede incluir más de una corrección. Los destinatarios inferidos se distinguen de los hablantes identificados por el guion.

1. `SAT_021_B000.json` · `7888`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B000.

   Original (inglés): The data in the internal RAM could not be erased. (Formatting failed.)

   Antes: Los datos en la memoria RAM interna no se pudieron borrar.

   Ahora: No se pudieron borrar los datos de la RAM interna. Ha fallado el formateo.

2. `SAT_021_B000.json` · `8079`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B000.

   Original (inglés): The data in the cartridge RAM could not be erased. (Formatting failed.)

   Antes: Los datos en la memoria RAM del cartucho no se pudieron borrar.

   Ahora: No se pudieron borrar los datos de la RAM del cartucho. Ha fallado el formateo.

3. `SAT_021_B000.json` · `9969`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Car to plant

   Antes: Viaje a la fábrica

   Ahora: Coche a fábrica

4. `SAT_022_B010.json` · `17274`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): That's right. You're never allowed to hurt a human, whatever the reason.

   Antes: Nunca se te permite hacer daño a un humano, sea cual sea la razón.

   Ahora: Así es. Nunca debes hacer daño a un ser humano, sea cual sea el motivo.

5. `SAT_022_B010.json` · `20464`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): They kill people, copy their appearance and secretly take their places. Their numbers grow steadily.

   Antes: Matan a la gente, copian su apariencia y toman sus lugares en secreto.

   Ahora: Matan a la gente, copian su aspecto y la suplantan en secreto. Su número no deja de crecer.

6. `SAT_022_B010.json` · `21020`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): JUNKERs have special powers that ordinary police officers don't. Here are the rules.

   Antes: Los JUNKER tienen poderes especiales que los policías ordinarios no tienen.

   Ahora: Los JUNKER tienen poderes especiales que los policías ordinarios no tienen. Estas son las normas.

7. `SAT_022_B010.json` · `21749`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): But I want you to use your military experience to find out what the Snatchers really are. Nobody's figured that out yet.

   Antes: Pero quiero que uses tu experiencia militar para averiguar quiénes son realmente los Snatchers.

   Ahora: Quiero que uses tu experiencia militar para averiguar qué son realmente los Snatchers. Aún nadie lo ha descubierto.

8. `SAT_022_B010.json` · `23590`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): A hermit crab? How rude!

   Antes: ¿Un cangrejo ermitaño?

   Ahora: ¿Un cangrejo ermitaño? ¡Qué falta de respeto!

9. `SAT_022_B010.json` · `25012`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): A Runner's job is dangerous. Nanomachines are essential.

   Antes: El trabajo de un agente de campo es peligroso.

   Ahora: El trabajo de un agente de campo es peligroso. Las nanomáquinas son imprescindibles.

10. `SAT_022_B010.json` · `25206`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): With nanomachines, you won't even catch a cold. You'll always be healthy.

   Antes: Con las nanomáquinas, ni siquiera te cogerás un resfriado.

   Ahora: Con las nanomáquinas no pillarás ni un resfriado. Siempre estarás sano.

11. `SAT_022_B010.json` · `30637`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): This is the Shooting range. JUNKERs practice here to improve their aim.

   Antes: Los JUNKER entrenan aquí para mejorar su tiro.

   Ahora: Esta es la galería de tiro. Los JUNKER entrenan aquí para mejorar su puntería.

12. `SAT_022_B010.json` · `31762`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): A perfect score on your first try. I'm impressed.

   Antes: Una puntuación perfecta en tu primer intento. Estoy impresionado.

   Ahora: Puntuación perfecta al primer intento. Estoy impresionada.

13. `SAT_022_B010.json` · `31916`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B010.

   Original (inglés): You did it again! Amazing, Gillian!

   Antes: ¡Lo has hecho otra vez, Gillian!

   Ahora: ¡Otra vez! ¡Increíble, Gillian!

14. `SAT_022_B010.json` · `32557`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Your aim looks good. Now stay calm and make sure you can tell civilians from Snatchers.

   Antes: Ahora mantente tranquilo y asegúrate de distinguir a los civiles de los Snatchers.

   Ahora: Tienes buena puntería. Ahora mantén la calma y asegúrate de distinguir a los civiles de los Snatchers.

15. `SAT_022_B010.json` · `32638`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Your aim isn't bad. Now stay calm and make sure you can tell civilians from Snatchers.

   Antes: Ahora mantente tranquilo y asegúrate de distinguir a los civiles de los Snatchers.

   Ahora: No tienes mala puntería. Ahora mantén la calma y asegúrate de distinguir a los civiles de los Snatchers.

16. `SAT_022_B010.json` · `32960`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): I'm worried about all those wasted shots. Try to cut them down.

   Antes: Estoy preocupado por todos esos tiros desperdiciados. Intenta reducirlos.

   Ahora: Me preocupan todos esos disparos fallidos. Intenta reducirlos.

17. `SAT_022_B010.json` · `33963`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): No wasted shots, but I'm not impressed. You hit far too many civilians.

   Antes: No hay disparos desperdiciados, pero no estoy impresionado. Has golpeado a demasiados civiles.

   Ahora: No has desperdiciado disparos, pero no estoy impresionada. Has disparado a demasiados civiles.

18. `SAT_022_B010.json` · `34177`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Oh, brother. Not hitting civilians is the only thing you got right.

   Antes: No golpear a civiles es lo único que has hecho bien.

   Ahora: Madre mía. Lo único que has hecho bien es no disparar a los civiles.

19. `SAT_022_B010.json` · `35350`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): You're really working hard. I'm impressed, and it's only your first day.

   Antes: Trabajas muy duro, estoy impresionado y es tu primer día.

   Ahora: Trabajas muy duro. Estoy impresionada, y eso que es tu primer día.

20. `SAT_022_B010.json` · `36071`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Where do you think you're looking? Honestly!

   Antes: ¿A dónde crees que estás mirando?

   Ahora: ¿Adónde crees que miras? ¡Será posible!

21. `SAT_022_B010.json` · `36677`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): He drinks a bit, but he's kind and old-fashioned. Everyone calls him Pops.

   Antes: Bebé un poco, pero es amable y anticuado.

   Ahora: Bebe un poco, pero es amable y de la vieja escuela. Todos lo llaman "el Viejo".

22. `SAT_022_B010.json` · `37029`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): Harry's incredibly lucky. I hear he was in Moscow during the Catastrophe, and it was a miracle they rescued him.

   Antes: He oído que estaba en Moscú durante la Catástrofe, y fue un milagro que lo rescataran.

   Ahora: Harry tiene una suerte increíble. Dicen que estaba en Moscú durante la Catástrofe. Fue un milagro que lo rescataran.

23. `SAT_022_B010.json` · `38435`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): That won't do. The younger crowd will laugh at you.

   Antes: La juventud se reirá de ti.

   Ahora: Así no vas a ninguna parte. Los jóvenes se reirán de ti.

24. `SAT_022_B010.json` · `40684`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B010.

   Original (inglés): They're fine. The tires have a service inspection stamp too.

   Antes: Los neumáticos también tienen un sello de inspección de servicio.

   Ahora: Los neumáticos también llevan el sello de la revisión. Están en buen estado.

25. `SAT_023_B020.json` · `10599`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B020.

   Original (inglés): That's impossible! I can't see anything!

   Antes: ¡No puedo ver nada!

   Ahora: ¡Es imposible! ¡No veo nada!

26. `SAT_023_B020.json` · `11795`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): What's this? I'm picking up something near Little John.

   Antes: Estoy detectando algo cerca de Little John.

   Ahora: ¿Qué es esto? Detecto algo cerca de Little John.

27. `SAT_023_B020.json` · `11860`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B020.

   Original (inglés): I thought Little John had shut down completely.

   Antes: Pensé que Little John había cerrado por completo.

   Ahora: Creía que Little John se había apagado por completo.

28. `SAT_023_B020.json` · `12124`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): Little John's remains are scattered everywhere. It's awful.

   Antes: Los restos de Little John están dispersos por todas partes.

   Ahora: Los restos de Little John están esparcidos por todas partes. Es horrible.

29. `SAT_023_B020.json` · `13602`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): All I can hear is dripping water and Little John's circuits shorting out.

   Antes: Todo lo que oigo es el goteo del agua y los circuitos de Little John cortándose.

   Ahora: Solo oigo el goteo del agua y los cortocircuitos de Little John.

30. `SAT_023_B020.json` · `14771`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): Where are you going? That figure we thought was a Snatcher went the other way.

   Antes: Esa figura que creíamos que era un Snatcher se fue por el otro lado.

   Ahora: ¿Adónde vas? La figura que creíamos que era un Snatcher se fue por el otro lado.

31. `SAT_024_B030.json` · `8000`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): The victims are mainly people with little social power. The name comes from the resemblance to medieval witch hunts.

   Antes: Las víctimas suelen ser personas sin poder social. De ahí su parecido con las cazas de brujas medievales.

   Ahora: Las víctimas suelen ser personas sin poder social. El nombre alude a las cazas de brujas medievales.

32. `SAT_024_B030.json` · `15860`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): It links directly to the city's traffic management system for automatic operation. Drivers can switch between automatic and manual control.

   Antes: Se conecta directamente con el sistema de gestión del tráfico de la ciudad para funcionar automáticamente.

   Ahora: Se conecta al sistema de tráfico de la ciudad para circular automáticamente. El conductor puede alternar entre el control automático y el manual.

33. `SAT_024_B030.json` · `16232`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Its body is made from advanced engineering plastic, carbon fiber, and ceramic. It is extremely light

   Antes: Su cuerpo está hecho de plástico de ingeniería avanzada, fibra de carbono y cerámica

   Ahora: Está hecho de polímeros de alto rendimiento, fibra de carbono y cerámica. Es extremadamente ligero

34. `SAT_024_B030.json` · `16343`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): and resists deformation from temperature changes. The grip and trigger are ergonomically designed to fit the user's hand.

   Antes: El agarre y el gatillo están diseñados ergonómicamente para adaptarse a la mano del usuario.

   Ahora: y no se deforma con los cambios de temperatura. La empuñadura y el gatillo se adaptan ergonómicamente a la mano del usuario.

35. `SAT_024_B030.json` · `16629`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): It spins a network of sensor threads from its rear and fires its needle gun at anyone who touches them. It has jet propulsion and can jump.

   Antes: Gira una red de hilos de sensores desde atrás y dispara con su pistola de aguja a cualquiera que los toque.

   Ahora: Teje por detrás una red de hilos sensores y dispara agujas a quien los toca. Tiene propulsión a reacción y puede saltar.

36. `SAT_024_B030.json` · `18029`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): November 3, 2042: A KBC news anchor is exposed as a Snatcher and eliminated. Its remains self-destruct.

   Antes: El 3 de noviembre de 2042: Un presentador de noticias de KBC es expuesto como un Snatcher y eliminado.

   Ahora: 3 de noviembre de 2042: se descubre que un presentador de KBC es un Snatcher y se lo elimina. Sus restos se autodestruyen.

37. `SAT_024_B030.json` · `18136`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): November 15: The leader of a progressive new religious group is exposed as a Snatcher. It catches fire in a traffic accident during pursuit.

   Antes: 15 de noviembre: El líder de un nuevo grupo religioso progresista es expuesto como un Snatcher.

   Ahora: 15 de noviembre: se descubre que el líder de un nuevo grupo religioso progresista es un Snatcher. Se incendia en un accidente de tráfico durante la persecución.

38. `SAT_024_B030.json` · `18233`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): November 20: The former president of a biotechnology company is exposed as a Snatcher and eliminated. Its remains are stolen during transport.

   Antes: 20 de noviembre: el ex presidente de una empresa de biotecnología es expuesto como un Snatcher y eliminado.

   Ahora: 20 de noviembre: el expresidente de una empresa de biotecnología resulta ser un Snatcher y es eliminado. Sus restos son robados durante el traslado.

39. `SAT_024_B030.json` · `19132`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): other 7%. Estimated unregistered population: 1.2 million.

   Antes: 7%. Población no registrada estimada: 1,2 millones.

   Ahora: Otros: 7 %. Población no registrada estimada: 1,2 millones.

40. `SAT_024_B030.json` · `20222`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): as a massively parallel neural computer capable of extremely fast processing. As the city's central information system,

   Antes: como una computadora neuronal masivamente paralela capaz de procesar extremadamente rápido.

   Ahora: como un ordenador neuronal de procesamiento masivo en paralelo y gran velocidad. Como sistema central de información de la ciudad,

41. `SAT_024_B030.json` · `20661`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): It is also harmful to humans. Inhaling large quantities causes respiratory problems and can sometimes lead to fatal shock.

   Antes: La inhalación en grandes cantidades causa problemas respiratorios y, a veces, puede llevar a un choque fatal.

   Ahora: También perjudica a los humanos. Inhalarlo en grandes cantidades causa problemas respiratorios y puede provocar un choque mortal.

42. `SAT_024_B030.json` · `22521`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): creates tolerance. Stopping use can cause central nervous system failure.

   Antes: Dejar de usarlo puede causar una falla del sistema nervioso central.

   Ahora: genera tolerancia. Dejar de consumirlo puede causar un fallo del sistema nervioso central.

43. `SAT_024_B030.json` · `24261`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Ordinary taxis are driverless vehicles controlled by the Automated Traffic System. Riding one requires proof of citizenship.

   Antes: Los taxis ordinarios son vehículos sin conductor controlados por el Sistema de Tráfico Automático.

   Ahora: Los taxis normales circulan sin conductor, controlados por el Sistema Automático de Tráfico. Para viajar hay que acreditar la ciudadanía.

44. `SAT_024_B030.json` · `28462`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Changing the software lets them perform different shows. Programs for traditional arts such as kabuki and noh have recently become popular.

   Antes: Los programas de arte tradicional como el kabuki y el noh se han vuelto populares recientemente.

   Ahora: Cambiar el programa permite representar distintos espectáculos. Últimamente se han popularizado los de artes tradicionales, como el kabuki y el noh.

45. `SAT_024_B030.json` · `31728`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): In today's highly computerized society, deleting personal records means giving up one's social identity. The growing number of Freemen

   Antes: En la sociedad altamente informática de hoy, borrar los registros personales significa renunciar a la identidad social

   Ahora: En la sociedad informatizada actual, borrar los datos personales supone renunciar a la identidad social. El número creciente de Freemen

46. `SAT_024_B030.json` · `31837`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): has caused serious problems in some areas, particularly for public safety and employment.

   Antes: la situación de los trabajadores en el mercado de trabajo ha causado graves problemas en algunos sectores, en particular en lo que se refiere a la seguridad pública y el empleo.

   Ahora: ha causado graves problemas en varios ámbitos, sobre todo en la seguridad pública y el empleo.

47. `SAT_024_B030.json` · `32411`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): As a result, the Chinese became the city's second-largest population group after the Japanese. Their living standards remain low, and most

   Antes: Como resultado, los chinos se convirtieron en el segundo grupo de población más grande de la ciudad después de los japoneses

   Ahora: Así, los chinos se convirtieron en el segundo grupo de población tras los japoneses. Su nivel de vida sigue siendo bajo y la mayoría

48. `SAT_024_B030.json` · `32520`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): have no choice but to live in the southern slums.

   Antes: no tienen más remedio que vivir en los barrios bajos del sur.

   Ahora: no tiene más remedio que vivir en los barrios bajos del sur.

49. `SAT_024_B030.json` · `32573`

   Habla / emisor: Gaudi: archivo o etiqueta del terminal, sin voz identificada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Información consultada en la base de datos de JUNKER.

   Original (inglés): Many Chinese immigrants resent this situation. Most have joined underground groups, forming a society beyond the authorities' reach.

   Antes: La mayoría se han unido a grupos clandestinos, formando una sociedad más allá del alcance de las autoridades.

   Ahora: Muchos inmigrantes chinos están resentidos por esta situación. La mayoría se une a grupos clandestinos y forma una sociedad fuera del alcance de las autoridades.

50. `SAT_025_B040.json` · `6716`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B040.

   Original (inglés): I've lost those memories too. That's why.

   Antes: Yo también he perdido esos recuerdos.

   Ahora: Yo también he perdido esos recuerdos. Por eso.

51. `SAT_025_B040.json` · `16988`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Data search failed.. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Record: March 2038. Referred for prosecution for illegal Host Mother operations. Advanced medical license revoked.

   Antes: Registro: marzo de 2038. Enviado a procesamiento por operaciones ilegales de la Madre Huésped.

   Ahora: Historial: marzo de 2038. Procesado por operaciones ilegales de maternidad subrogada. Se le revoca la licencia médica superior.

52. `SAT_025_B040.json` · `17073`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Data search failed.. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): September 2040. Arrested for operating an unlicensed clinic, Queen Hospital. Intermediate medical license suspended.

   Antes: Septiembre de 2040, arrestado por operar una clínica sin licencia, Hospital Queen.

   Ahora: Septiembre de 2040: detenido por dirigir una clínica sin licencia, el Hospital Queen. Se le suspende la licencia médica intermedia.

53. `SAT_025_B040.json` · `17265`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Data search failed.. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Family: none. No updated data for 2042.

   Antes: No hay datos actualizados para 2042.

   Ahora: Familia: ninguna. No hay datos actualizados para 2042.

54. `SAT_025_B040.json` · `17312`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Data search failed.. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): September 2040. Arrested for operating an unlicensed clinic, Queen Hospital. Intermediate medical license suspended.

   Antes: Septiembre de 2040, arrestado por operar una clínica sin licencia, Hospital Queen.

   Ahora: Septiembre de 2040: detenido por dirigir una clínica sin licencia, el Hospital Queen. Se le suspende la licencia médica intermedia.

55. `SAT_025_B040.json` · `21095`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Alice Gibson. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Height: 165 centimeters. Blood type B.

   Antes: Alto: 165 centímetros. Tipo sanguíneo B.

   Ahora: Altura: 165 centímetros. Grupo sanguíneo B.

56. `SAT_025_B040.json` · `21138`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): 'Gabiin' Dubious sayings 1 Apparently expresses a heavy shock.

   Antes: "Gabiin" frases dudosas 1 Aparentemente expresa un fuerte choque.

   Ahora: "Gabiin". Excusas dudosas, número 1: al parecer expresa una fuerte impresión.

57. `SAT_025_B040.json` · `21213`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): 'Not my bug' Dubious sayings 2 It's your bug, mate. Yours.

   Antes: "No es mi insecto" frases dudosas 2 Es tu insecto, amigo.

   Ahora: "No es fallo mío". Excusas dudosas, número 2: sí que es fallo tuyo, colega. Tuyo.

58. `SAT_025_B040.json` · `21282`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): 'A nice picture instead' Dubious sayings 3 Stop making it a trade, I said.

   Antes: "Una buena imagen en su lugar" frases dudosas 3 Dejar de tratarlo como un intercambio, dije.

   Ahora: "Una buena imagen en su lugar". Excusas dudosas, número 3: te he dicho que no es un trueque.

59. `SAT_025_B040.json` · `21371`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): 'It's Act 1' Dubious sayings 4 Mr. So-and-so's words of resignation. Too sad...

   Antes: "Es el Acto 1" frases dudosas 4 Palabras de renuncia del Sr. Así

   Ahora: "Es el acto 1". Excusas dudosas, número 4: palabras de resignación del señor Fulano. Qué triste...

60. `SAT_025_B040.json` · `21462`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): 'Going home today...' Dubious sayings 5 Go game at home if you like, but fix bugs first.

   Antes: "Voy a casa hoy"... Dicimos dudosos 5 Ir al juego en casa si quieres, pero arreglar los insectos primero.

   Ahora: "Hoy me voy a casa...". Excusas dudosas, número 5: juega en casa si quieres, pero arregla antes los fallos.

61. `SAT_025_B040.json` · `21561`

   Habla / emisor: Gaudi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Texto del banco B040.

   Original (inglés): 'Little elves' Dubious sayings 6 ♪I'm a little elf, fixing bugs at midnight. Sob.

   Antes: "Pequeños elfos" Dicciones dudosas 6 ♪Soy un pequeño elfo, arreglando insectos a medianoche.

   Ahora: "Pequeños elfos". Excusas dudosas, número 6: ♪Soy un pequeño elfo que arregla fallos a medianoche. (Sollozos).

62. `SAT_025_B040.json` · `21981`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Mr. Big. Real name unknown.. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): His true identity remains a mystery. Some believe the organization invented him to confuse police investigations.

   Antes: Algunos creen que la organización lo inventó para confundir las investigaciones policiales.

   Ahora: Su verdadera identidad sigue siendo un misterio. Se cree que la organización lo inventó para despistar a la policía.

63. `SAT_025_B040.json` · `22377`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de David Johnson. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): October 19, 2042: Critically wounded by a Snatcher's cannon blast to the head while investigating with colleague S. Glazer. Left in a vegetative state.

   Antes: 19 de octubre de 2042: Herido críticamente por una explosión de un cañón de Snatcher en la cabeza mientras investigaba con su colega S. Glazer.

   Ahora: 19 de octubre de 2042: un Snatcher le disparó un cañonazo en la cabeza mientras investigaba con S. Glazer. Sufrió heridas críticas y quedó en estado vegetativo.

64. `SAT_025_B040.json` · `22641`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Schultz Deckard. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): October 22, 2042: Killed by a Snatcher hiding in his home when he returned from an investigation. He was forty-seven.

   Antes: 22 de octubre de 2042: asesinado por un Snatcher que se escondía en su casa cuando regresó de una investigación.

   Ahora: 22 de octubre de 2042: asesinado al volver de una investigación por un Snatcher oculto en su casa. Tenía 47 años.

65. `SAT_025_B040.json` · `22997`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Shinobu Deckard. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): Wife of Schultz Deckard. October 22, 2042: Attacked and killed by a Snatcher at home. She was forty-five.

   Antes: Esposa de Schultz Deckard. 22 de octubre de 2042: Atacada y asesinada por un Snatcher en su casa.

   Ahora: Esposa de Schultz Deckard. El 22 de octubre de 2042 un Snatcher la atacó y asesinó en su casa. Tenía 45 años.

66. `SAT_025_B040.json` · `23325`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Rika Deckard. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): October 22, 2042: Attacked and killed by a Snatcher at home. She was seventeen.

   Antes: El 22 de octubre de 2042 fue atacada y asesinada por un Snatcher en su casa.

   Ahora: 22 de octubre de 2042: un Snatcher la atacó y asesinó en su casa. Tenía 17 años.

67. `SAT_025_B040.json` · `23597`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Show Deckard. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): October 22, 2042: Attacked and killed by a Snatcher at home. He was thirteen.

   Antes: El 22 de octubre de 2042 fue atacado y asesinado por un Snatcher en su casa.

   Ahora: 22 de octubre de 2042: un Snatcher lo atacó y asesinó en su casa. Tenía 13 años.

68. `SAT_025_B040.json` · `23913`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de Sergio Glazer. Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): October 19, 2042: Killed by a Snatcher's cannon while investigating with colleague D. Johnson. He was thirty-three.

   Antes: El 19 de octubre de 2042 fue asesinado por un cañón de Snatcher mientras investigaba con su colega D. Johnson.

   Ahora: 19 de octubre de 2042: muerto por el cañón de un Snatcher mientras investigaba con su compañero D. Johnson. Tenía 33 años.

69. `SAT_025_B040.json` · `25064`

   Habla / emisor: Gaudi: ficha escrita, sin intervención hablada.

   Se dirige a: Gillian Seed (hombre), como usuario del terminal.

   Contexto: Ficha de . Si aparece «Mensaje», la primera persona corresponde a esa persona, no a Gaudi.

   Original (inglés): On June 18, Blucher and Wellington defeated him at Waterloo. This is called the Hundred Days' Reign.

   Antes: El 18 de junio, Blucher y Wellington lo derrotaron en Waterloo El reinado de cien días.

   Ahora: El 18 de junio, Blucher y Wellington lo derrotaron en Waterloo. A este periodo se lo conoce como el reinado de los Cien Días.

70. `SAT_027_B060.json` · `13365`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): I'm sorry. I was so lonely I couldn't stand it.

   Antes: Lo siento, estaba tan solo que no podía soportarlo.

   Ahora: Lo siento. Me sentía tan sola que no podía soportarlo.

71. `SAT_027_B060.json` · `13604`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B060.

   Original (inglés): I'm on my way out, Gillian. I have to hang up. Sorry.

   Antes: Estoy saliendo, Gillian, tengo que colgar.

   Ahora: Tengo que salir, Gillian. Debo colgar. Lo siento.

72. `SAT_027_B060.json` · `13987`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Jamie Seed / Lorraine (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B060.

   Original (inglés): I don't care if my memory never comes back, Jamie. I want us to start over!

   Antes: No me importa si mi memoria nunca vuelve, Jamie. ¡Quiero que comenzemos de nuevo!

   Ahora: Me da igual no recuperar nunca la memoria, Jamie. ¡Volvamos a empezar!

73. `SAT_027_B060.json` · `14171`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Jamie Seed / Lorraine (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B060.

   Original (inglés): We can make new memories, Jamie! Together.

   Antes: Podemos crear nuevos recuerdos, Jamie.

   Ahora: ¡Podemos crear nuevos recuerdos, Jamie! ¡Juntos!

74. `SAT_027_B060.json` · `15475`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Jamie Seed / Lorraine (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B060.

   Original (inglés): Stay in at night, Jamie. That's when the Snatchers come out. It's dangerous.

   Antes: Quédate en casa por la noche, Jamie. Es cuando salen los Snatchers.

   Ahora: Quédate en casa por la noche, Jamie. Los Snatchers salen a esas horas. Es peligroso.

75. `SAT_027_B060.json` · `15548`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): I'll be fine. They wouldn't snatch someone like me. They only target VIPs, don't they?

   Antes: No secuestrarían a alguien como yo. Solo atacan a VIP, ¿verdad?

   Ahora: Estaré bien. No suplantarían a alguien como yo. Solo van a por personas influyentes, ¿no?

76. `SAT_027_B060.json` · `16030`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): What is it? Just tell me.

   Antes: ¿Qué pasa?

   Ahora: ¿Qué pasa? Dímelo.

77. `SAT_027_B060.json` · `18302`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): You never know. Older men appeal to me these days.

   Antes: Los hombres mayores me atraen ahora.

   Ahora: Nunca se sabe. Últimamente me atraen los hombres mayores.

78. `SAT_027_B060.json` · `18415`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Jamie Seed / Lorraine (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B060.

   Original (inglés): What have you been dreaming about, Jamie? Still having that dream?

   Antes: ¿De qué has estado soñando, Jamie?

   Ahora: ¿Con qué sueñas, Jamie? ¿Sigues teniendo aquel sueño?

79. `SAT_028_B070.json` · `10892`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B070.

   Original (inglés): This must be a message from Napoleon, Gillian. I'm sure of it.

   Antes: Este debe ser un mensaje de Napoleón, Gillian.

   Ahora: Tiene que ser un mensaje de Napoleón, Gillian. Estoy seguro.

80. `SAT_029_B080.json` · `13350`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): An unknown painter? What an odd still life.

   Antes: ¿Un pintor desconocido?

   Ahora: ¿Un pintor desconocido? Qué bodegón tan extraño.

81. `SAT_029_B080.json` · `16558`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): A restaurant that serves whale meat? None comes to mind.

   Antes: ¿Un restaurante que sirva carne de ballena?

   Ahora: ¿Un restaurante que sirva carne de ballena? No me viene ninguno a la cabeza.

82. `SAT_029_B080.json` · `19153`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): A photo of Gibson? Show it around and retrace his steps.

   Antes: Muéstrelo a su alrededor y rastrear sus pasos.

   Ahora: ¿Una foto de Gibson? Enséñala por ahí para reconstruir sus pasos.

83. `SAT_029_B080.json` · `22180`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B080.

   Original (inglés): What's wrong? You're acting strangely, Gillian.

   Antes: Estás actuando de manera extraña, Gillian.

   Ahora: ¿Qué te pasa? Te estás comportando de forma extraña, Gillian.

84. `SAT_029_B080.json` · `22215`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): You're interested in me, aren't you? I knew it!

   Antes: Estás interesado en mí, ¿verdad?

   Ahora: Te intereso, ¿verdad? ¡Lo sabía!

85. `SAT_029_B080.json` · `23340`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Why don't you look for him? Knowing Jean, he must have left a clue.

   Antes: Conociendo a Jean, debe haber dejado una pista.

   Ahora: ¿Por qué no lo buscas? Conociendo a Jean, seguro que dejó alguna pista.

86. `SAT_029_B080.json` · `24168`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): Yes, it was in Gibson's coat pocket. He was a kind man, just as you said.

   Antes: Sí, estaba en el bolsillo del abrigo de Gibson.

   Ahora: Sí, estaba en el bolsillo del abrigo de Gibson. Era un buen hombre, como tú decías.

87. `SAT_029_B080.json` · `24399`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): Sniff, sniff. You smell nice.

   Antes: Huele bien, huele bien.

   Ahora: Snif, snif... Qué bien hueles.

88. `SAT_029_B080.json` · `26901`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): That's no good. If you leave a woman alone...

   Antes: Si dejas a una mujer sola...

   Ahora: Eso no está bien. Si dejas sola a una mujer...

89. `SAT_029_B080.json` · `29611`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Harry Benson (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): Halley's Comet? Then you're still young?

   Antes: ¿Entonces todavía eres joven?

   Ahora: ¿El cometa Halley? Entonces todavía eres joven.

90. `SAT_029_B080.json` · `31134`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Joy Division? I've heard that somewhere.

   Antes: He oído eso en alguna parte.

   Ahora: ¿Joy Division? Me suena de algo.

91. `SAT_029_B080.json` · `31744`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Harry Benson (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): What do they cost? They must be expensive.

   Antes: ¿Cuánto cuestan?

   Ahora: Deben de ser caros. ¿Cuánto cuestan?

92. `SAT_029_B080.json` · `32210`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Harry Benson (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B080.

   Original (inglés): Yes, it was in Gibson's coat pocket. So you knew about it too.

   Antes: Sí, estaba en el bolsillo del abrigo de Gibson.

   Ahora: Sí, estaba en el bolsillo del abrigo de Gibson. Así que tú también lo sabías.

93. `SAT_029_B080.json` · `36383`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B080.

   Original (inglés): This could mean something. Let's keep this chess piece as evidence, Metal.

   Antes: Mantengamos esta pieza de ajedrez como evidencia, Metal.

   Ahora: Puede que signifique algo. Guardemos esta pieza de ajedrez como prueba, Metal.

94. `SAT_029_B080.json` · `36833`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): We could face another shootout with the Snatchers at any time. Keep practicing regularly.

   Antes: Podríamos enfrentarnos a otro tiroteo con los Snatchers en cualquier momento.

   Ahora: En cualquier momento podemos volver a enfrentarnos a los Snatchers. No dejes de practicar.

95. `SAT_029_B080.json` · `40100`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): This ID card certifies all your authority as a JUNKER. Keep it safe.

   Antes: Esta tarjeta de identidad certifica toda su autoridad como JUNKER.

   Ahora: Este carné acredita tus atribuciones como JUNKER. Cuídalo bien.

96. `SAT_030_B090.json` · `20`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B090.

   Original (inglés): I'm a dummy file. Oh, my!

   Antes: - Soy un archivo falso.

   Ahora: Soy un archivo de prueba. ¡Vaya!

97. `SAT_032_B0B0.json` · `6361`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): You always have a comment, don't you? I bet you don't have any friends.

   Antes: Siempre tienes un comentario, ¿no?

   Ahora: Siempre tienes algo que decir, ¿eh? Seguro que no tienes amigos.

98. `SAT_032_B0B0.json` · `9145`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): Wait. The Moscow Olympics? The last Olympics in Moscow were

   Antes: ¿Las últimas Olimpiadas de Moscú fueron el día de hoy?

   Ahora: Espera. ¿Los Juegos Olímpicos de Moscú? Los últimos se celebraron

99. `SAT_032_B0B0.json` · `9236`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0B0.

   Original (inglés): before the Catastrophe, at the end of the twentieth century!

   Antes: Antes de la Catástrofe, a finales del siglo XX.

   Ahora: antes de la Catástrofe, a finales del siglo XX.

100. `SAT_032_B0B0.json` · `12423`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Jamie Seed / Lorraine (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B0B0.

   Original (inglés): Sniff, sniff. Mmm, Jamie!

   Antes: ¡Hola, Jamie!

   Ahora: Snif, snif... Mmm, ¡Jamie!

101. `SAT_032_B0B0.json` · `16007`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): This ID card certifies all your authority as a JUNKER. Keep it safe.

   Antes: Esta tarjeta de identidad certifica toda su autoridad como JUNKER.

   Ahora: Este carné acredita tus atribuciones como JUNKER. Cuídalo bien.

102. `SAT_033_B0C0.json` · `12653`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): Really? You're a JUNKER? Then prove it!

   Antes: ¿En serio, que eres un JUNKER?

   Ahora: ¿En serio? ¿Eres un JUNKER? ¡Pues demuéstralo!

103. `SAT_033_B0C0.json` · `13255`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): But that's not enough. Answer my questions!

   Antes: ¡Pero eso no es suficiente!

   Ahora: ¡Pero con eso no basta! ¡Responde a mis preguntas!

104. `SAT_033_B0C0.json` · `13305`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): What are you showing her?! Honestly!

   Antes: ¿Qué le estás mostrando?

   Ahora: ¿Qué le estás enseñando? ¡Será posible!

105. `SAT_033_B0C0.json` · `15210`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Catherine Gibson (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): How's that? Right, isn't it?

   Antes: ¿Qué tal eso?

   Ahora: ¿A que he acertado?

106. `SAT_033_B0C0.json` · `16179`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): That particular detail is missing from my data. I'm sorry.

   Antes: Ese detalle en particular falta en mis datos.

   Ahora: No tengo ese dato. Lo siento.

107. `SAT_033_B0C0.json` · `16607`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B0C0.

   Original (inglés): What is it, Gillian? I'm glad to see you.

   Antes: ¿Qué pasa, Gillian?

   Ahora: ¿Qué pasa, Gillian? Me alegro de verte.

108. `SAT_033_B0C0.json` · `17317`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Catherine Gibson (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B0C0.

   Original (inglés): Catherine, this must have been a terrible shock. Have some candy. It might cheer you up.

   Antes: Catherine, esto debe haber sido un terrible choque. Toma un caramelo, puede animarte.

   Ahora: Catherine, debes de estar destrozada. Toma un caramelo. Quizá te anime un poco.

109. `SAT_033_B0C0.json` · `17390`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): Thank you. Oh, this was my favorite candy when I was little!

   Antes: ¡Este fue mi caramelo favorito cuando era pequeña!

   Ahora: ¡Gracias! ¡Eran mis caramelos favoritos de pequeña!

110. `SAT_033_B0C0.json` · `17478`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Catherine Gibson (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): I didn't. So this was your favorite?

   Antes: No lo hice. ¿Así que esto era tu favorito?

   Ahora: No lo sabía. ¿Así que eran tus favoritos?

111. `SAT_033_B0C0.json` · `20930`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): There's nothing there! Another fly?

   Antes: ¿No hay nada ahí?

   Ahora: ¡Ahí no hay nada! ¿Otra mosca?

112. `SAT_033_B0C0.json` · `22751`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): I'm proud of my father.

   Antes: Estoy orgulloso de mi padre.

   Ahora: Estoy orgullosa de mi padre.

113. `SAT_033_B0C0.json` · `23114`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): You haven't seen her, have you? Why not give her a video call?

   Antes: ¿Por qué no le haces una llamada por vídeo?

   Ahora: No la has visto, ¿verdad? ¿Por qué no la llamas por el videoteléfono?

114. `SAT_033_B0C0.json` · `23928`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Catherine Gibson (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): Modeling? You're a model?

   Antes: ¿Eres modelo?

   Ahora: ¿Modelo? ¿Tú eres modelo?

115. `SAT_033_B0C0.json` · `26900`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Catherine Gibson (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B0C0.

   Original (inglés): Catherine, what about tonight? Care to keep me company?

   Antes: Catherine, ¿qué tal esta noche?

   Ahora: Catherine, ¿qué tal esta noche? ¿Me haces compañía?

116. `SAT_033_B0C0.json` · `27242`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Catherine Gibson (mujer) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B0C0.

   Original (inglés): Catherine, look out! Get down!

   Antes: ¡Catherine, ten cuidado, baja!

   Ahora: ¡Catherine, cuidado! ¡Agáchate!

117. `SAT_033_B0C0.json` · `27275`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Catherine Gibson (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): Get down, I said!! Catherine!

   Antes: ¡Baja, dije! ¡Catherine!

   Ahora: ¡Que te agaches, Catherine!

118. `SAT_033_B0C0.json` · `28013`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): I'll be all right. I can go back to modeling if I need money.

   Antes: Puedo volver a ser modelo si necesito dinero.

   Ahora: Estaré bien. Si necesito dinero, puedo volver a trabajar de modelo.

119. `SAT_034_B0D0.json` · `8830`

   Habla / emisor: Hombre (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Yeah! FIRE! Whoosh!

   Antes: ¡Sí, el fuego!

   Ahora: ¡Sí! ¡FUEGO! ¡Fuuush!

120. `SAT_034_B0D0.json` · `9770`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0D0.

   Original (inglés): What are you talking about? Those are long johns! Honestly.

   Antes: ¿De qué estás hablando? ¡Esos son calzoncillos largos!

   Ahora: ¿De qué hablas? ¡Son calzoncillos largos! ¡Será posible!

121. `SAT_034_B0D0.json` · `11322`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): ...Heh heh...

   Antes: ¿Qué es eso?

   Ahora: Je, je...

122. `SAT_034_B0D0.json` · `12311`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0D0.

   Original (inglés): Made it up? Why, you...!

   Antes: ¿Se lo inventó?

   Ahora: ¿Se lo ha inventado? ¡Pero será...!

123. `SAT_034_B0D0.json` · `12876`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0D0.

   Original (inglés): A Snatcher?! Aah!

   Antes: ¿Un Snatcher?

   Ahora: ¿Un Snatcher? ¡Aaah!

124. `SAT_034_B0D0.json` · `13051`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): We're done, right? Can I go now?

   Antes: Ya hemos terminado, ¿verdad?

   Ahora: Ya hemos terminado, ¿no? ¿Puedo irme?

125. `SAT_034_B0D0.json` · `13341`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Done already? What a cheapskate! I'm a busy man.

   Antes: ¿Ya terminado? ¡Qué patinillo! Soy un hombre ocupado.

   Ahora: ¿Ya está? ¡Qué tacaño! Soy un hombre muy ocupado.

126. `SAT_034_B0D0.json` · `13485`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): Sorry I couldn't help. See you.

   Antes: Siento no haber podido ayudarte.

   Ahora: Siento no haberte ayudado. Hasta luego.

127. `SAT_034_B0D0.json` · `16729`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): A popular drug in the city. It's a powerful hallucinogen, a type of neuro-LSD that damages the nervous system.

   Antes: Es un poderoso alucinógeno, un tipo de neuro-LSD que daña el sistema nervioso.

   Ahora: Una droga muy popular en la ciudad. Es un potente alucinógeno, un tipo de neuro-LSD que daña el sistema nervioso.

128. `SAT_034_B0D0.json` · `19509`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0D0.

   Original (inglés): A fortune-teller. People always need something to believe in.

   Antes: La gente siempre necesita algo en lo que creer.

   Ahora: Una adivina. La gente siempre necesita creer en algo.

129. `SAT_034_B0D0.json` · `19977`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): This ID confirms all your authority as a JUNKER. Keep it safe.

   Antes: Esta identificación confirma toda su autoridad como JUNKER.

   Ahora: Este carné acredita tus atribuciones como JUNKER. Cuídalo bien.

130. `SAT_035_B0E0.json` · `6738`

   Habla / emisor: Transeúnte (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Hey, move it! Why are you standing in the middle of the road?

   Antes: ¿Por qué estás parado en medio de la carretera?

   Ahora: ¡Eh, muévete! ¿Por qué te paras en medio de la calle?

131. `SAT_035_B0E0.json` · `6848`

   Habla / emisor: Transeúnte (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Who's that! Standing around in a daze? You're blocking the street. Get moving, country boy!

   Antes: ¿Quién es ese? ¿Estás parado ahí como aturdido, bloqueando la calle?

   Ahora: ¡Eh, tú! ¿Qué haces ahí embobado? Estás estorbando. ¡Muévete, paleto!

132. `SAT_035_B0E0.json` · `9464`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0E0.

   Original (inglés): A fly. Damn.

   Antes: Una mosca.

   Ahora: Una mosca. Maldita sea.

133. `SAT_035_B0E0.json` · `9843`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Here it comes! Well?

   Antes: ¡Aquí viene!

   Ahora: ¡Ahí viene! ¿Qué tal?

134. `SAT_035_B0E0.json` · `10243`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B0E0.

   Original (inglés): First the factory ruins, now this. Flies really do follow you, Gillian.

   Antes: Primero las ruinas de la fábrica, ahora esto.

   Ahora: Primero en la fábrica y ahora aquí. Está claro que las moscas te siguen, Gillian.

135. `SAT_035_B0E0.json` · `10667`

   Habla / emisor: Dependiente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): How's the mask? Glad you bought it?

   Antes: ¿Cómo está la máscara?

   Ahora: ¿Qué tal la máscara? ¿Te alegras de haberla comprado?

136. `SAT_035_B0E0.json` · `10725`

   Habla / emisor: Locutor (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Thank you for shopping with us. Here at Joy Division...

   Antes: Gracias por ir de compras con nosotros.

   Ahora: Gracias por comprar en nuestras tiendas. Aquí, en Joy Division...

137. `SAT_035_B0E0.json` · `12170`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): Look! Replica Moai and Koitsu masks. They're beautifully made.

   Antes: ¡Mira! Replica de las máscaras Moai y Koitsu.

   Ahora: ¡Mira! Réplicas de las máscaras de Moai y Koitsu. Están muy bien hechas.

138. `SAT_035_B0E0.json` · `16031`

   Habla / emisor: Dependiente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): A full-face mask? Which one?

   Antes: ¿Una máscara para toda la cara?

   Ahora: ¿Una máscara que cubra toda la cara? ¿Cuál quieres?

139. `SAT_035_B0E0.json` · `17827`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): A video call here would be a bad idea. This is a black-market shop.

   Antes: Una llamada por videoteléfono aquí sería una mala idea.

   Ahora: No conviene hacer una videollamada aquí. Estamos en una tienda del mercado negro.

140. `SAT_035_B0E0.json` · `21186`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0E0.

   Original (inglés): I know. (Fat chance!)

   Antes: Lo sé. ¡Por supuesto!

   Ahora: Lo sé. (¡Ni de broma!)

141. `SAT_036_B0F0.json` · `5029`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B0F0.

   Original (inglés): Take off the mask, Gillian. People will laugh if you wear it outside.

   Antes: Quita la máscara, Gillian, la gente se reirá si la llevas afuera.

   Ahora: Quítate la máscara, Gillian. La gente se reirá si sales con ella puesta.

142. `SAT_036_B0F0.json` · `5100`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0F0.

   Original (inglés): Oh, right. There. It's off.

   Antes: Sí, ya está.

   Ahora: Ah, sí. Ya está, me la he quitado.

143. `SAT_036_B0F0.json` · `5180`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0F0.

   Original (inglés): I know. There, it's off.

   Antes: Ya lo sé, está apagado.

   Ahora: Ya lo sé. Ya está, me la he quitado.

144. `SAT_036_B0F0.json` · `6609`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): What a lively place. The doormen are fighting over customers.

   Antes: Los porteros se pelean por los clientes.

   Ahora: Qué ambientazo. Los porteros se disputan a los clientes.

145. `SAT_036_B0F0.json` · `8416`

   Habla / emisor: Pregonero (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): Isabella will be dancing through next week. Come again.

   Antes: Isabella bailará la semana que viene. Vuelve pronto.

   Ahora: Isabella bailará hasta la semana que viene. Vuelve pronto.

146. `SAT_036_B0F0.json` · `9291`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B0F0.

   Original (inglés): (Playing dumb. He was just talking about the shop.)

   Antes: Estaba hablando de la tienda.

   Ahora: (Se hace el tonto. Si hace un momento hablaba de la tienda.)

147. `SAT_036_B0F0.json` · `10121`

   Habla / emisor: Pregonero (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): The real Isabella. Seeing a star like her in person is a once-in-a-lifetime chance.

   Antes: Ver a una estrella como ella en persona es una oportunidad única.

   Ahora: La auténtica Isabella. Ver a una estrella así en persona es una oportunidad única en la vida.

148. `SAT_036_B0F0.json` · `11283`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pregonero / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0F0.

   Original (inglés): Isabella Velvet? The twenty-first century's Marilyn Monroe? That Isabella? Wow!

   Antes: Isabel Velvet¿La Marilyn Monroe del siglo XXI, esa Isabel? ¡Vaya!

   Ahora: ¿Isabella Velvet? ¿La Marilyn Monroe del siglo XXI? ¿Esa Isabella? ¡Vaya!

149. `SAT_036_B0F0.json` · `11802`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Pregonero (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0F0.

   Original (inglés): You're right. That was careless. I'll take off the mask.

   Antes: Tienes razón, fue descuidado. Me quito la máscara.

   Ahora: Tienes razón. Ha sido un descuido. Me quitaré la máscara.

150. `SAT_036_B0F0.json` · `12582`

   Habla / emisor: Pregonero (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): If you take your mask off again, it'll upset the other guests. Please understand.

   Antes: Si te quitas la máscara otra vez, molestarás a los demás invitados.

   Ahora: Si vuelves a quitarte la máscara, molestarás a los demás invitados. Por favor, entiéndelo.

151. `SAT_036_B0F0.json` · `13252`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): This ID confirms all your authority as a JUNKER. Keep it safe.

   Antes: Esta identificación confirma toda su autoridad como JUNKER.

   Ahora: Este carné acredita tus atribuciones como JUNKER. Cuídalo bien.

152. `SAT_036_B0F0.json` · `15465`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0F0.

   Original (inglés): Did I eat that much? Wasn't it you?

   Antes: - ¿Me comí tanto?

   Ahora: ¿Yo he comido tanto? ¿No habrás sido tú?

153. `SAT_037_B100.json` · `17391`

   Habla / emisor: Simon (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Watch those hands! I'll whip you!

   Antes: ¡Cuidado con esas manos!

   Ahora: ¡Cuidado con esas manos! ¡Te daré con el látigo!

154. `SAT_037_B100.json` · `18542`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): You're on duty! Honestly!

   Antes: ¡Estás de servicio!

   Ahora: ¡Estás de servicio! ¡Será posible!

155. `SAT_037_B100.json` · `19278`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Dueño (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): Gulp, gulp. Ahh! That hits the spot!

   Antes: ¡Golp, golp! ¡Eso es justo!

   Ahora: Glup, glup... ¡Ah! ¡Qué bien sienta!

156. `SAT_037_B100.json` · `19404`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Isabella Velvet (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): You've been a big help. Thank you.

   Antes: Ha sido de gran ayuda.

   Ahora: Me ha ayudado mucho. Gracias.

157. `SAT_037_B100.json` · `20574`

   Habla / emisor: Isabella Velvet (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Haven't you had enough? You should feel lucky just to see me this close.

   Antes: Deberías sentirte afortunado por verme tan cerca.

   Ahora: ¿No has tenido bastante? Deberías sentirte afortunado por verme tan de cerca.

158. `SAT_037_B100.json` · `21476`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Isabella Velvet (mujer) / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): Yes! Heh heh heh!

   Antes: ¡Sí, sí, sí!

   Ahora: ¡Sí! Je, je, je.

159. `SAT_037_B100.json` · `23656`

   Habla / emisor: Isabella Velvet (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): My hologram movie starts filming next month. I need to start preparing for the role.

   Antes: Mi película de hologramas comienza a rodarse el próximo mes.

   Ahora: El rodaje de mi película holográfica empieza el mes que viene. Tengo que prepararme para el papel.

160. `SAT_037_B100.json` · `25011`

   Habla / emisor: Isabella Velvet (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Where are you taking me? It had better be exciting, or I'm going home.

   Antes: Será mejor que sea emocionante, o me voy a casa.

   Ahora: ¿Adónde me llevas? Más vale que sea divertido o me vuelvo a casa.

161. `SAT_037_B100.json` · `25165`

   Habla / emisor: Isabella Velvet (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Is that your way of asking me out? You'll have to try harder.

   Antes: ¿Es esa tu manera de invitarme a salir?

   Ahora: ¿Así me invitas a salir? Tendrás que esforzarte más.

162. `SAT_037_B100.json` · `25321`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Rejected again. First Jamie, now her.

   Antes: Primero Jamie, ahora ella.

   Ahora: Otro rechazo. Primero Jamie y ahora ella.

163. `SAT_037_B100.json` · `25859`

   Habla / emisor: Isabella Velvet (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): You're looking for this man? He looks familiar, but I can't remember.

   Antes: Parece familiar, pero no me acuerdo.

   Ahora: ¿Buscas a este hombre? Me suena su cara, pero no consigo recordar de qué.

164. `SAT_037_B100.json` · `26301`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B100.

   Original (inglés): Don't be so vulgar, Metal. Grow up.

   Antes: No seas tan vulgar, Metal.

   Ahora: No seas tan vulgar, Metal. Madura de una vez.

165. `SAT_037_B100.json` · `28466`

   Habla / emisor: Dueño (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): You really know your Konami games! I'm glad to hear it. Today's on the house.

   Antes: Me alegro de oírlo, hoy es de la casa.

   Ahora: ¡Sí que conoces los juegos de Konami! Me alegro. Hoy invita la casa.

166. `SAT_037_B100.json` · `29384`

   Habla / emisor: Dueño (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): She's dancing here through the end of the month. Look, she's on right now.

   Antes: Ella bailará aquí hasta el final del mes.

   Ahora: Baila aquí hasta finales de mes. Mira, está actuando ahora mismo.

167. `SAT_037_B100.json` · `29595`

   Habla / emisor: Dueño (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): She's great, isn't she? She used to dance here before she was famous.

   Antes: Ella bailaba aquí antes de ser famosa.

   Ahora: Es fantástica, ¿verdad? Bailaba aquí antes de hacerse famosa.

168. `SAT_037_B100.json` · `30230`

   Habla / emisor: Dueño (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): Shall I bring you some? It's quite a delicacy.

   Antes: ¿Quieres que te traiga algo?

   Ahora: ¿Quieres que te traiga un poco? Es todo un manjar.

169. `SAT_037_B100.json` · `31689`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): You never learn, do you? You'll get thrown out.

   Antes: Nunca aprendes, ¿verdad?

   Ahora: Nunca aprendes, ¿eh? Te van a echar.

170. `SAT_037_B100.json` · `33939`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B100.

   Original (inglés): Did I eat that much? Wasn't it you?

   Antes: - ¿Me comí tanto?

   Ahora: ¿Yo he comido tanto? ¿No habrás sido tú?

171. `SAT_038_B110.json` · `10441`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Why don't you join us and become a Freeman? Come by whenever you've had enough.

   Antes: ¿Por qué no te unes a nosotros y te conviertes en un Freeman?

   Ahora: ¿Por qué no te unes a nosotros y te haces Freeman? Ven cuando te hartes de todo.

172. `SAT_038_B110.json` · `10563`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Well, Alphaville has records on us developers. Look us up next time you access it.

   Antes: Alphaville tiene registros sobre nosotros los desarrolladores.

   Ahora: Alphaville tiene fichas sobre nosotros, los desarrolladores. Búscanos la próxima vez que lo uses.

173. `SAT_038_B110.json` · `11463`

   Habla / emisor: Freeman (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): We look after him. Even after what they did, he still calls his son's name at night.

   Antes: Incluso después de lo que hicieron, sigue llamando el nombre de su hijo por la noche.

   Ahora: Nosotros lo cuidamos. Incluso después de lo que le hicieron, sigue llamando a su hijo por las noches.

174. `SAT_038_B110.json` · `11723`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): They have their own ways of living. Let's leave it at that.

   Antes: Tienen sus propias formas de vivir.

   Ahora: Cada uno vive a su manera. Dejémoslo ahí.

175. `SAT_038_B110.json` · `12234`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): My records are no use here. Let's ask around.

   Antes: Mis registros no sirven aquí.

   Ahora: Mis registros no sirven aquí. Preguntemos a la gente.

176. `SAT_038_B110.json` · `13359`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): I'm detecting no movement at all. He's out. Let's come back later.

   Antes: No detecto ningún movimiento, está fuera.

   Ahora: No detecto ningún movimiento. No está en casa. Volvamos más tarde.

177. `SAT_038_B110.json` · `17766`

   Habla / emisor: Iván Rodríguez (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): I've got nothing to do with it! Nothing!

   Antes: ¡No tengo nada que ver con esto!

   Ahora: ¡No tengo nada que ver con esto! ¡Nada!

178. `SAT_038_B110.json` · `17906`

   Habla / emisor: Iván Rodríguez (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): Stop! Please, don't! Help!

   Antes: ¡Por favor, no lo haga!

   Ahora: ¡Pare! ¡Por favor, no lo haga! ¡Socorro!

179. `SAT_038_B110.json` · `18032`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): It's just as filthy as the living room. Honestly!

   Antes: Es tan sucio como la sala de estar.

   Ahora: Está tan sucio como el salón. ¡Será posible!

180. `SAT_039_B120.json` · `10095`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): No doubt about it! This is Nielsen's apartment.

   Antes: Este es el apartamento de Nielsen.

   Ahora: ¡No hay duda! Este es el apartamento de Nielsen.

181. `SAT_039_B120.json` · `13817`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Lisa Nielsen (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): That's not the issue. An unlicensed taxi has no records of his working hours.

   Antes: Un taxi sin licencia no tiene registros de su horario de trabajo.

   Ahora: Ese no es el problema. Los taxis sin licencia no registran sus horarios de trabajo.

182. `SAT_039_B120.json` · `13978`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Lisa Nielsen (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): Was your husband home around eight last Thursday evening? Or was he working?

   Antes: ¿Su marido estaba en casa a las ocho del jueves por la noche?

   Ahora: ¿Su marido estaba en casa el jueves pasado hacia las ocho de la tarde? ¿O estaba trabajando?

183. `SAT_039_B120.json` · `18174`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): There's a hidden cabinet behind the mirror! Actually, no, there isn't.

   Antes: ¡Hay un armario escondido detrás del espejo!

   Ahora: ¡Hay un armario oculto detrás del espejo! Bueno, no, en realidad no lo hay.

184. `SAT_039_B120.json` · `18724`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): This ID card certifies all your authority as a JUNKER. Take good care of it.

   Antes: Esta tarjeta de identidad certifica toda su autoridad como JUNKER.

   Ahora: Este carné acredita tus atribuciones como JUNKER. Cuídalo bien.

185. `SAT_039_B120.json` · `20699`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B120.

   Original (inglés): Family life? Maybe that doesn't suit a JUNKER.

   Antes: Quizá eso no encaje con un JUNKER.

   Ahora: ¿Vida en familia? Quizá no encaje con un JUNKER.

186. `SAT_042_B150.json` · `13301`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B150.

   Original (inglés): Find Catherine, Gillian. Whatever it takes.

   Antes: Encuentra a Catherine, Gillian.

   Ahora: Encuentra a Catherine, Gillian. Cueste lo que cueste.

187. `SAT_042_B150.json` · `13398`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B150.

   Original (inglés): You're becoming quite a JUNKER, Gillian. Your eyes look sharper.

   Antes: Te estás convirtiendo en un verdadero JUNKER, Gillian.

   Ahora: Te estás convirtiendo en todo un JUNKER, Gillian. Tienes una mirada más decidida.

188. `SAT_042_B150.json` · `13899`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): They exploit people's trust in each other. Remember that.

   Antes: Explotan la confianza de la gente entre sí.

   Ahora: Se aprovechan de la confianza que tenemos en los demás. No lo olvides.

189. `SAT_042_B150.json` · `14182`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Of course not! What floor do you think we're on?

   Antes: ¿En qué piso crees que estamos?

   Ahora: ¡Claro que no! ¿En qué piso crees que estamos?

190. `SAT_042_B150.json` · `14254`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Stop that! That painting is special. Don't touch it!

   Antes: Esa pintura es especial. ¡No la toques!

   Ahora: ¡Para! Ese cuadro es especial. ¡No lo toques!

191. `SAT_042_B150.json` · `14413`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B150.

   Original (inglés): You're a full-fledged JUNKER now, Gillian. I have nothing more to teach you.

   Antes: Ahora eres un JUNKER de pleno derecho, Gillian.

   Ahora: Ya eres un JUNKER de pleno derecho, Gillian. No me queda nada que enseñarte.

192. `SAT_042_B150.json` · `14765`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Benson Cunningham, jefe de JUNKER (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): Training wheels? I don't like that comparison.

   Antes: No me gusta esa comparación.

   Ahora: ¿Ruedines? No me gusta esa comparación.

193. `SAT_042_B150.json` · `15540`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Your estranged wife works at the Kobe Pharmaceutical Research Institute, doesn't she? You could ask her.

   Antes: Tu esposa trabaja en el Instituto de Investigación Farmacéutica de Kobe, ¿verdad?

   Ahora: Tu mujer, de la que estás separado, trabaja en el Instituto de Investigación Farmacéutica de Kobe, ¿no? Podrías preguntarle.

194. `SAT_042_B150.json` · `16645`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): The circumstances suggest there's something there. Investigate it thoroughly.

   Antes: Las circunstancias sugieren que hay algo ahí.

   Ahora: Todo apunta a que hay algo ahí. Investígalo a fondo.

195. `SAT_042_B150.json` · `16704`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): I can't be certain, but it's likely to be their hospital. Or to have been.

   Antes: No puedo estar seguro, pero es probable que fuera su hospital.

   Ahora: No puedo asegurarlo, pero parece ser su hospital. O lo fue.

196. `SAT_042_B150.json` · `17710`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Officially, you don't exist. You mustn't exist.

   Antes: Oficialmente, usted no existe.

   Ahora: Oficialmente, usted no existe. Ni debe existir.

197. `SAT_042_B150.json` · `17826`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): You and your wife are a military secret. In fact, one of the West's highest secrets. Even I haven't been told the truth.

   Antes: Tú y tu esposa sois un secreto militar. De hecho, uno de los más altos de Occidente.

   Ahora: Tú y tu mujer sois un secreto militar, de los mejor guardados de Occidente. Ni siquiera a mí me han contado la verdad.

198. `SAT_042_B150.json` · `18511`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): What is it? Go ahead.

   Antes: ¿Qué pasa?

   Ahora: ¿Qué pasa? Dime.

199. `SAT_042_B150.json` · `19871`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B150.

   Original (inglés): (The Chief doesn't know? I guess he wasn't that close to Gibson.)

   Antes: Supongo que no estaba tan cerca de Gibson.

   Ahora: (¿El jefe no lo sabe? Supongo que no tenía mucha confianza con Gibson.)

200. `SAT_042_B150.json` · `20566`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Matches from Outer Heaven? Was Chin Shu Ho a regular there too?

   Antes: ¿Cin Shu Ho también era un visitante habitual?

   Ahora: ¿Cerillas del Outer Heaven? ¿Chin Shu Ho también iba por allí?

201. `SAT_042_B150.json` · `21029`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): What's this? Wasn't that in the neutral zone before the Catastrophe?

   Antes: ¿No fue en la zona neutral antes de la Catástrofe?

   Ahora: ¿Qué es esto? ¿No estaba en la zona neutral antes de la Catástrofe?

202. `SAT_042_B150.json` · `21521`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B150.

   Original (inglés): Welcome back, Gillian. How's the investigation going?

   Antes: Bienvenida, Gillian. ¿Cómo va la investigación?

   Ahora: Bienvenido, Gillian. ¿Cómo va la investigación?

203. `SAT_042_B150.json` · `21621`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B150.

   Original (inglés): Welcome back, Gillian. I'm glad to see you safe again.

   Antes: Bienvenida, Gillian. Me alegro de verte a salvo de nuevo.

   Ahora: Bienvenido, Gillian. Me alegro de verte de nuevo a salvo.

204. `SAT_042_B150.json` · `22220`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Now's our chance. Let's search HQ a little more while they're both out.

   Antes: Ahora es nuestra oportunidad. Busquemos el cuartel general un poco más mientras ambos están fuera.

   Ahora: Es nuestra oportunidad. Registremos un poco más la sede mientras los dos están fuera.

205. `SAT_042_B150.json` · `23167`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Not just Harry and the Chief, but me too? That hurts.

   Antes: ¿No solo Harry y el Jefe, sino también yo?

   Ahora: ¿No solo Harry y el jefe, sino yo también? Eso duele.

206. `SAT_042_B150.json` · `23970`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Mysterious and attractive. But it must be hard for a person to have no memories.

   Antes: Misteriosa y atractiva, pero debe ser difícil no tener recuerdos.

   Ahora: Misterioso y atractivo. Pero debe de ser duro vivir sin recuerdos.

207. `SAT_042_B150.json` · `24776`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): We cracked the code in that medical record. We know the patient's name.

   Antes: Hemos descifrado el código en ese registro médico.

   Ahora: Hemos descifrado el historial médico. Sabemos cómo se llama el paciente.

208. `SAT_042_B150.json` · `26300`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): He's seemed a little restless lately. He appeared to be looking into something.

   Antes: Parecía un poco inquieto últimamente.

   Ahora: Últimamente parecía algo inquieto. Daba la impresión de que estaba investigando algo.

209. `SAT_042_B150.json` · `26483`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mika Slayton (mujer) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): A heavy smoker? So those matches were Harry's?

   Antes: ¿Entonces esos fósforos eran de Harry?

   Ahora: ¿Un fumador empedernido? ¿Entonces esas cerillas eran de Harry?

210. `SAT_042_B150.json` · `34658`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): It may sound old-fashioned, but trust your instincts. A detective needs them.

   Antes: Puede sonar anticuado, pero confía en tus instintos.

   Ahora: Aunque suene anticuado, fíate de tu instinto. Un detective lo necesita.

211. `SAT_042_B150.json` · `34975`

   Habla / emisor: Harry Benson (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): I'd never be able to face Jean if anything happened to her. I'm counting on you!

   Antes: ¡Nunca podría enfrentarme a Jean si le pasara algo!

   Ahora: Si le pasara algo, no podría volver a mirar a Jean a la cara. ¡Confío en ti!

212. `SAT_042_B150.json` · `36106`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Catherine couldn't possibly be in there! Honestly.

   Antes: ¡Catherine no podría estar ahí dentro!

   Ahora: ¡Catherine no puede estar ahí dentro! ¡Será posible!

213. `SAT_042_B150.json` · `37797`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): More Snatchers will appear disguised as civilians. It gets much more complicated.

   Antes: Más Snatchers aparecerán disfrazados de civiles.

   Ahora: Aparecerán más Snatchers disfrazados de civiles. La cosa se complica bastante.

214. `SAT_042_B150.json` · `39343`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): This ID card certifies all your authority as a JUNKER. Take good care of it.

   Antes: Esta tarjeta de identidad certifica toda su autoridad como JUNKER.

   Ahora: Este carné acredita tus atribuciones como JUNKER. Cuídalo bien.

215. `SAT_042_B150.json` · `41116`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Another perfect score? You're unbeatable!

   Antes: ¿Otra puntuación perfecta?

   Ahora: ¿Otra puntuación perfecta? ¡Eres imbatible!

216. `SAT_042_B150.json` · `41169`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B150.

   Original (inglés): A perfect score on Intermediate! You did it, Gillian!

   Antes: ¡Una puntuación perfecta en Intermediate!

   Ahora: ¡Puntuación perfecta en el nivel intermedio! ¡Lo has logrado, Gillian!

217. `SAT_042_B150.json` · `41681`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Incredible! My hat's off to you.

   Antes: Increíble, me quito el sombrero para ti.

   Ahora: Increíble. Me quito el sombrero ante ti.

218. `SAT_042_B150.json` · `41836`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Excellent! This training level seems too easy for you now.

   Antes: Este nivel de entrenamiento parece demasiado fácil para ti ahora.

   Ahora: ¡Excelente! Este nivel de entrenamiento ya te resulta demasiado fácil.

219. `SAT_042_B150.json` · `41897`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Excellent! No wasted shots, either.

   Antes: Ningún disparo desperdiciado.

   Ahora: ¡Excelente! Y sin desperdiciar ni un disparo.

220. `SAT_042_B150.json` · `42150`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): Well? Think a little more of me now?

   Antes: ¿Ahora piensas un poco más en mí?

   Ahora: ¿Qué? ¿Ahora me tienes en mejor concepto?

221. `SAT_042_B150.json` · `42240`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Keep it up. Waste fewer shots and you'll do even better.

   Antes: Manténlo así, desperdicia menos tiros y lo harás aún mejor.

   Ahora: Sigue así. Si desperdicias menos disparos, lo harás aún mejor.

222. `SAT_042_B150.json` · `42371`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B150.

   Original (inglés): How's that? Perfect! No complaints now, right?

   Antes: ¿No hay quejas ahora, verdad?

   Ahora: ¿Qué te parece? ¡Perfecto! Ahora no tendrás quejas, ¿no?

223. `SAT_042_B150.json` · `43983`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): No wasted shots. More training will help. Your aim seems good.

   Antes: No hubo tiros desperdiciados. Más entrenamiento te ayudará.

   Ahora: Ningún tiro desperdiciado. Entrenar más te vendrá bien. Parece que tienes buena puntería.

224. `SAT_042_B150.json` · `44070`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Few wasted shots, but your hit rate needs work. Your judgment is sound, though.

   Antes: Pocos tiros desperdiciados, pero tu tasa de acierto necesita trabajo.

   Ahora: Has fallado pocos tiros, pero debes mejorar la puntería. Eso sí, distingues bien a los enemigos.

225. `SAT_042_B150.json` · `47460`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): But it's your first time. You'll improve as you get used to it.

   Antes: Pero es tu primera vez, mejoras a medida que te acostumbras.

   Ahora: Es tu primera vez. Mejorarás a medida que te acostumbres.

226. `SAT_042_B150.json` · `48081`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): You're a Runner! You're the one who has to eliminate the Snatchers!

   Antes: ¡Eres el que tiene que eliminar a los Snatchers!

   Ahora: ¡Eres un agente de campo! ¡Te corresponde a ti eliminar a los Snatchers!

227. `SAT_043_B160.json` · `5426`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B160.

   Original (inglés): And Harry's matches. Which one is it?

   Antes: Y los fósforos de Harry. ¿Cuál es el suyo?

   Ahora: Y las cerillas de Harry. ¿Cuál será?

228. `SAT_043_B160.json` · `6233`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B160.

   Original (inglés): Matches and a note.

   Antes: Fósforos y un papel.

   Ahora: Cerillas y una nota.

229. `SAT_044_B170.json` · `2406`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B170.

   Original (inglés): What are you doing? We need to find out whose medical record that is, right away!

   Antes: ¡Debemos averiguar de quién es ese historial médico, ahora mismo!

   Ahora: ¿Qué haces? ¡Tenemos que averiguar de quién es ese historial médico ahora mismo!

230. `SAT_044_B170.json` · `3126`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B170.

   Original (inglés): Why would you go home at a time like this? We need to find Catherine!

   Antes: ¿Por qué irías a casa en un momento como este?

   Ahora: ¿Cómo puedes pensar en volver a casa ahora? ¡Tenemos que encontrar a Catherine!

231. `SAT_044_B170.json` · `3768`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B170.

   Original (inglés): Where are you going? We need to hurry to Queen Hospital.

   Antes: ¿Adónde vas? ¡Tenemos que ir al hospital Queen!

   Ahora: ¿Adónde vas? ¡Tenemos que ir deprisa al hospital Queen!

232. `SAT_045_B180.json` · `11534`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): When the music stops, you'll be connected to a girl. Be nice to her!

   Antes: Cuando la música se detenga, estarás conectado a una chica.

   Ahora: Cuando pare la música, te pasaremos con una chica. ¡Sé amable con ella!

233. `SAT_045_B180.json` · `11792`

   Habla / emisor: Joven (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): That makes it super exciting. Sup-citing, for short!

   Antes: Eso lo hace muy emocionante.

   Ahora: Por eso es superemocionante. ¡Superemo, para abreviar!

234. `SAT_045_B180.json` · `12155`

   Habla / emisor: Joven (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Buy it for me and I will show you a super good time. Sup-good-time!

   Antes: Comprela para mí y te mostraré un buen momento.

   Ahora: Cómpramela y te lo haré pasar superbien. ¡Superbien!

235. `SAT_045_B180.json` · `12453`

   Habla / emisor: Joven (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Forget it. Negotiations are over. Or for short...

   Antes: Olvida eso. Las negociaciones han terminado.

   Ahora: Olvídalo. Se acabó la negociación. O, para abreviar...

236. `SAT_045_B180.json` · `13015`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): A quiz, huh? They said we could win a fabulous prize.

   Antes: Dijeron que podríamos ganar un fabuloso premio.

   Ahora: ¿Un concurso? Dijeron que podíamos ganar un premio fabuloso.

237. `SAT_045_B180.json` · `16294`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): The other night, he rang for a nurse. I thought it was strange,

   Antes: La otra noche, llamó a una enfermera.

   Ahora: La otra noche llamó a una enfermera. Me pareció extraño,

238. `SAT_045_B180.json` · `16957`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): One evening, I was making dinner for one when the doorbell rang. Ding-dong!

   Antes: Una noche, estaba preparando la cena para uno cuando sonó la campana de la puerta.

   Ahora: Una noche estaba preparando la cena para mí cuando sonó el timbre. ¡Din, don!

239. `SAT_045_B180.json` · `17227`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): He was a car salesman. At first, he opened a brochure and explained the details.

   Antes: Al principio abrió un folleto y le explicó los detalles.

   Ahora: Era vendedor de coches. Al principio abrió un folleto y me explicó los detalles.

240. `SAT_045_B180.json` · `17647`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B180.

   Original (inglés): Hey, Metal! You hung up on her!

   Antes: Hey, Metal, ¿has colgado?

   Ahora: ¡Eh, Metal! ¡Le has colgado!

241. `SAT_045_B180.json` · `19191`

   Habla / emisor: Servicio o grabación telefónica; hablante sin identificar.

   Se dirige a: Gillian Seed (hombre), como persona que llama; inferido por contexto.

   Contexto: Servicio telefónico. No atribuir el género del hablante sin comprobar la grabación.

   Original (inglés): This call is recorded automatically. Please remain calm.

   Antes: Esta llamada se graba automáticamente.

   Ahora: Esta llamada se graba automáticamente. Mantenga la calma.

242. `SAT_045_B180.json` · `19907`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Didn't you know? Spending the night in line is fashionable now.

   Antes: Pasar la noche en fila es de moda ahora.

   Ahora: ¿No lo sabías? Ahora está de moda pasar la noche haciendo cola.

243. `SAT_045_B180.json` · `20283`

   Habla / emisor: Contestador (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Hello, Toyama residence. Oh, it's you again.

   Antes: Hola, la residencia Toyama.

   Ahora: Hola, casa de Toyama. Ah, eres tú otra vez.

244. `SAT_045_B180.json` · `21307`

   Habla / emisor: Mizutani (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): We are having a blast! I am hanging out with Nakatani, KUNIZO, and the gang!

   Antes: Estoy pasando el rato con Nakatani, KUNIZO y la pandilla.

   Ahora: ¡Nos lo estamos pasando en grande! Estoy con Nakatani, KUNIZO y los demás.

245. `SAT_045_B180.json` · `22527`

   Habla / emisor: Adachi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): This game will be fun. This game will be fun. This game will be fun.

   Antes: Este juego será divertido, este juego será divertido.

   Ahora: Este juego será divertido. Este juego será divertido. Este juego será divertido.

246. `SAT_045_B180.json` · `23046`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) / Yoshitomi (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Y-You're hearing things. Never mind. Ha ha!

   Antes: Estás escuchando cosas. ¡No importa!

   Ahora: S-serán imaginaciones tuyas. No hagas caso. ¡Ja, ja!

247. `SAT_045_B180.json` · `23739`

   Habla / emisor: Yoshitomi (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): D-daft sod...

   Antes: Qué mierda...

   Ahora: Me-menudo idiota...

248. `SAT_045_B180.json` · `23805`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B180.

   Original (inglés): (Pretending he's out? That must have hurt.)

   Antes: ¿Fingir que está fuera?

   Ahora: (¿Finge que no está? Eso debió de dolerle.)

249. `SAT_045_B180.json` · `24372`

   Habla / emisor: Objeto (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Woof! Grr! Woof!

   Antes: ¡Grr! ¡Gr! ¡Gr!

   Ahora: ¡Guau! ¡Grrr! ¡Guau!

250. `SAT_045_B180.json` · `24934`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Naoya (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Oh, er, yes. I'm f-fine.

   Antes: Sí, estoy muy bien.

   Ahora: Ah... Sí, estoy b-bien.

251. `SAT_045_B180.json` · `26257`

   Habla / emisor: Komatsubara (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pensamiento o aparte; no hay destinatario hablado explícito.

   Contexto: Texto del banco B180.

   Original (inglés): (Next up, a keylock!)

   Antes: A continuación, una llave de llave

   Ahora: ¡Ahora, una llave de brazo!

252. `SAT_045_B180.json` · `26297`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Hno. Kom. / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): All that over one cigarette? Ugly.

   Antes: ¿Todo eso por un cigarrillo?

   Ahora: ¿Todo eso por un cigarrillo? Qué mal rollo.

253. `SAT_045_B180.json` · `29398`

   Habla / emisor: Himoo (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B180.

   Original (inglés): Eh, Gillian. Something you want of me? Out with it, then.

   Antes: Gillian, ¿algo que quieras de mí?

   Ahora: Eh, Gillian. ¿Querías algo de mí? Venga, suéltalo.

254. `SAT_045_B180.json` · `30406`

   Habla / emisor: Kagami (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): Hold on.... Oh, I'm free for once. All right.

   Antes: Espera... estoy libre por una vez.

   Ahora: Espera... Por una vez estoy libre. De acuerdo.

255. `SAT_045_B180.json` · `31016`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Kiyokawa / Kagami (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): That goes both ways. Well then...

   Antes: Eso va en ambas direcciones.

   Ahora: Lo mismo te digo. Bueno, hasta luego...

256. `SAT_045_B180.json` · `32606`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Koshiki / Kiyokawa (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Please don't mind it. Next time, then, without fail.... I'll take my leave.

   Antes: La próxima vez, sin falta... me voy.

   Ahora: No se preocupe. La próxima vez, sin falta... Me despido.

257. `SAT_045_B180.json` · `32952`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Kagami / Asahina (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): I will from now on. Well then.

   Antes: Lo haré de ahora en adelante.

   Ahora: Lo haré a partir de ahora. Hasta luego.

258. `SAT_045_B180.json` · `33150`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Asahina / Mikihara (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Got it. Well then.

   Antes: Ya lo tengo.

   Ahora: Entendido. Hasta luego.

259. `SAT_045_B180.json` · `33329`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Mikihara / Saotome (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Yes, I will. Bye, then.

   Antes: Sí, lo haré.

   Ahora: Sí, lo haré. Hasta luego.

260. `SAT_045_B180.json` · `33469`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Saotome / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B180.

   Original (inglés): Another time, then. Say hello to Yoshio.

   Antes: Entonces saluda a Yoshio.

   Ahora: Otra vez será, entonces. Saluda a Yoshio de mi parte.

261. `SAT_045_B180.json` · `37355`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B180.

   Original (inglés): So it seems. But given how often he uses 'Griffon', I fear mental contamination.

   Antes: Pero dado el frecuente uso de "Griffon", temo la contaminación mental.

   Ahora: Eso parece. Pero, con tanto usar el "Griffon", me temo que se le esté contaminando la mente.

262. `SAT_045_B180.json` · `38240`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B180.

   Original (inglés): What, Metal? I was just starting.

   Antes: ¿Qué, Metal?

   Ahora: ¿Qué pasa, Metal? Si acababa de empezar.

263. `SAT_045_B180.json` · `39923`

   Habla / emisor: Autor del diario de desarrollo; no identificado por nombre.

   Se dirige a: Lector del diario; no es una conversación.

   Contexto: Texto del diario accesible por el videoteléfono.

   Original (inglés): dev diary drizzle

   Antes: diario de desarrollo lluvia

   Ahora: Diario de desarrollo. Llovizna.

264. `SAT_046_B190.json` · `8382`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): Besides the registered hospitals, the city has countless illegal ones. Nobody could keep track of them all.

   Antes: Además de los hospitales registrados, la ciudad tiene incontables ilegales.

   Ahora: Además de los hospitales registrados, hay incontables clínicas ilegales. Nadie puede llevar la cuenta de todas.

265. `SAT_046_B190.json` · `8753`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B190.

   Original (inglés): The Kobe Pharmaceutical Research Institute? Of course! Jamie works there!

   Antes: ¿El Instituto de Investigación Farmacéutica de Kobe? ¡Claro!

   Ahora: ¿El Instituto de Investigación Farmacéutica de Kobe? ¡Claro! ¡Jamie trabaja allí!

266. `SAT_046_B190.json` · `9662`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Napoleón (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B190.

   Original (inglés): Three years? That's when the Snatchers appeared.

   Antes: Fue entonces cuando aparecieron los Snatchers.

   Ahora: ¿Tres años? Fue entonces cuando aparecieron los Snatchers.

267. `SAT_046_B190.json` · `9709`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): It grows right back even if they remove it. The affected areas are off-limits, but the wind carries the pollen into town.

   Antes: Las zonas afectadas están prohibidas, pero el viento arrastra el polen hasta la ciudad.

   Ahora: Vuelve a crecer aunque lo arranquen. Las zonas afectadas están cerradas, pero el viento lleva el polen hasta la ciudad.

268. `SAT_046_B190.json` · `10232`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): HOSPITAL OLEEN? What language is that?

   Antes: ¿Qué idioma es ese?

   Ahora: ¿HOSPITAL OLEEN? ¿Qué idioma es ese?

269. `SAT_046_B190.json` · `10327`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Napoleón (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B190.

   Original (inglés): Greedy as ever. Take it!

   Antes: ¡Avidoso como siempre!

   Ahora: ¡Tan avaricioso como siempre! ¡Toma!

270. `SAT_046_B190.json` · `13896`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): It's a wooden chess piece. The queen.

   Antes: Es una pieza de ajedrez de madera.

   Ahora: Es una pieza de ajedrez de madera: la reina.

271. `SAT_047_B1A0.json` · `6614`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B1A0.

   Original (inglés): This is definitely your building, Gillian. We can see your apartment window from here.

   Antes: Este es definitivamente tu edificio, podemos ver tu ventana desde aquí.

   Ahora: Este es tu edificio, Gillian. Desde aquí se ve la ventana de tu apartamento.

272. `SAT_047_B1A0.json` · `8719`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1A0.

   Original (inglés): Sniff, sniff. Yes, there's a smell. Something's here!

   Antes: Sí, hay un olor. ¡Algo está aquí!

   Ahora: Snif, snif. Sí, hay un olor. ¡Aquí hay algo!

273. `SAT_047_B1A0.json` · `8866`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): The enemy can't escape! Be brave!

   Antes: ¡El enemigo no puede escapar!

   Ahora: ¡El enemigo no tiene escapatoria! ¡Ánimo!

274. `SAT_047_B1A0.json` · `10544`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1A0.

   Original (inglés): Right! Let's have a sniff. Sniff, sniff... Mmm! What a lovely scent.

   Antes: ¡Vamos a olerla! Oler, oler... ¡qué aroma tan delicioso!

   Ahora: ¡Bien! Vamos a olerla... Snif, snif... ¡Mmm! ¡Qué aroma tan agradable!

275. `SAT_047_B1A0.json` · `14873`

   Habla / emisor: Catherine Gibson (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): I'm sure the hospital he found is on here.

   Antes: Estoy seguro de que el hospital que encontró está aquí.

   Ahora: Estoy segura de que el hospital que encontró está en esta lista.

276. `SAT_047_B1A0.json` · `20171`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): The chess piece Gibson carried. It points to Queen Hospital.

   Antes: La pieza de ajedrez que llevaba Gibson.

   Ahora: La pieza de ajedrez que llevaba Gibson. Señala al Hospital Queen.

277. `SAT_048_B1B0.json` · `3865`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1B0.

   Original (inglés): What? Oleen Hospital?

   Antes: ¿Qué? Oleen ¿El hospital?

   Ahora: ¿Qué? ¿El hospital Oleen?

278. `SAT_048_B1B0.json` · `7936`

   Habla / emisor: Cliente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): I don't know. Some other hospital, perhaps?

   Antes: ¿Otro hospital, quizá?

   Ahora: No lo sé. ¿Otro hospital, quizá?

279. `SAT_048_B1B0.json` · `8009`

   Habla / emisor: Cliente (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1B0.

   Original (inglés): You came here without knowing? It's a pet hospital. Sorry, I don't think they treat robots.

   Antes: Es un hospital de mascotas. Lo siento, no creo que traten robots.

   Ahora: ¿Has venido sin saberlo? Es un hospital para mascotas. Lo siento, no creo que atiendan robots.

280. `SAT_049_B1C0.json` · `7582`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1C0.

   Original (inglés): It's completely dead. It's a good thing we checked the disk Gibson left us.

   Antes: Es bueno que revisáramos el disco que Gibson nos dejó.

   Ahora: No funciona en absoluto. Menos mal que revisamos el disquete que nos dejó Gibson.

281. `SAT_050_B1D0.json` · `4925`

   Habla / emisor: Pregonero (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): What are you doing? What's gotten into you?

   Antes: ¿Qué estás haciendo?

   Ahora: ¿Qué haces? ¿Qué te ha dado?

282. `SAT_050_B1D0.json` · `5483`

   Habla / emisor: Pregonero (rótulo del hablante en el guion de Saturn).

   Se dirige a: Público o audiencia; sin interlocutor individual identificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): That's right. Quit throwing your weight around and use your head.

   Antes: Deja de tirarte el peso y usa tu cabeza.

   Ahora: Eso es. Deja de hacerte el importante y usa la cabeza.

283. `SAT_050_B1D0.json` · `5770`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Napoleón (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B1D0.

   Original (inglés): Napoleon! What's gotten into you? Quit fooling around!

   Antes: Napoleón, ¿qué te ha pasado?

   Ahora: ¡Napoleón! ¿Qué te pasa? ¡Deja de hacer el tonto!

284. `SAT_050_B1D0.json` · `6338`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Pregonero / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1D0.

   Original (inglés): That's it. Your voice sounds like his. It really does.

   Antes: Tu voz suena como la suya.

   Ahora: Eso es. Tu voz se parece a la suya. Muchísimo.

285. `SAT_050_B1D0.json` · `7836`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): It's all right. There's no one suspicious around so far.

   Antes: No hay nadie sospechoso hasta ahora.

   Ahora: Tranquilo. Por ahora no hay nadie sospechoso.

286. `SAT_050_B1D0.json` · `9058`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): Come on, you learned this in school! Check your textbook!

   Antes: Vamos, lo aprendiste en el colegio.

   Ahora: ¡Vamos, lo aprendiste en el colegio! ¡Mira tu libro de texto!

287. `SAT_050_B1D0.json` · `10025`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): What are you talking about? This is no time for that!

   Antes: ¡No es el momento para eso!

   Ahora: ¿De qué hablas? ¡Ahora no es momento para eso!

288. `SAT_050_B1D0.json` · `10586`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): What about the record? I don't know what you're getting at.

   Antes: No sé a qué se refiere.

   Ahora: ¿Qué pasa con el historial? No sé adónde quieres ir a parar.

289. `SAT_050_B1D0.json` · `10887`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1D0.

   Original (inglés): What do you mean? There's nothing to support that. Think carefully.

   Antes: No hay nada que lo respalde, piensa con cuidado.

   Ahora: ¿Qué quieres decir? No hay nada que lo demuestre. Piensa bien.

290. `SAT_051_B1E0.json` · `13553`

   Habla / emisor: Randam Hajile (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): An operating room, right? But it's not being used. That's odd.

   Antes: Una sala de operaciones, ¿verdad? Pero no se está utilizando.

   Ahora: Es un quirófano, ¿verdad? Pero no se usa. Qué raro.

291. `SAT_051_B1E0.json` · `15194`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): I have a light for situations like this. Use it if you need it.

   Antes: Tengo una luz para situaciones como esta.

   Ahora: Tengo una luz para situaciones así. Úsala si la necesitas.

292. `SAT_051_B1E0.json` · `18580`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): Understood. Turning on the light.

   Antes: Entendido, encendí la luz.

   Ahora: Entendido. Voy a encender la luz.

293. `SAT_051_B1E0.json` · `20205`

   Habla / emisor: Randam Hajile (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): You must have missed something. Let's look carefully. Trust your instincts.

   Antes: Debes haber perdido algo, veamos bien, confía en tus instintos.

   Ahora: Seguro que se te ha pasado algo por alto. Miremos bien. Confía en tu instinto.

294. `SAT_051_B1E0.json` · `20449`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B1E0.

   Original (inglés): Please be quiet, Gillian! They'll find us.

   Antes: Por favor, cállate, nos encontrarán.

   Ahora: Por favor, baja la voz, Gillian. Nos encontrarán.

295. `SAT_051_B1E0.json` · `20608`

   Habla / emisor: Randam Hajile (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): They could be hiding anywhere. Let's keep the talking to a minimum.

   Antes: Podrían estar escondidos en cualquier lugar.

   Ahora: Podrían estar escondidos en cualquier sitio. Hablemos lo menos posible.

296. `SAT_051_B1E0.json` · `20675`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B1E0.

   Original (inglés): Please be quiet, Gillian! They'll find us.

   Antes: Por favor, cállate, nos encontrarán.

   Ahora: Por favor, baja la voz, Gillian. Nos encontrarán.

297. `SAT_051_B1E0.json` · `23262`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1E0.

   Original (inglés): It's a wooden chess piece. The queen.

   Antes: Es una pieza de ajedrez de madera.

   Ahora: Es una pieza de ajedrez de madera: la reina.

298. `SAT_052_B1F0.json` · `2819`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1F0.

   Original (inglés): Impossible! We're going over 250 kilometers an hour. We can't survive this!

   Antes: Vamos a más de 250 kilómetros por hora. No podemos sobrevivir.

   Ahora: ¡Imposible! ¡Vamos a más de 250 kilómetros por hora! ¡No sobreviviremos!

299. `SAT_052_B1F0.json` · `4297`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B1F0.

   Original (inglés): I'll try the sand again! Here goes!

   Antes: Intentaré la arena otra vez.

   Ahora: ¡Volveré a probar con la arena! ¡Allá voy!

300. `SAT_052_B1F0.json` · `4653`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1F0.

   Original (inglés): Climate control activated! Cabin temperature rising. 24, 25, 26 degrees.

   Antes: La temperatura de la cabina está aumentando. 24, 25, 26 grados.

   Ahora: ¡Climatizador activado! Sube la temperatura de la cabina. 24, 25, 26 grados.

301. `SAT_053_B200.json` · `11374`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B200.

   Original (inglés): What are they doing here? All this equipment and these samples can't just be for treating skin cancer.

   Antes: Todo este equipo y estas muestras no pueden ser solo para tratar el cáncer de piel.

   Ahora: ¿Qué estarán haciendo aquí? Todo este equipo y estas muestras no pueden ser solo para tratar el cáncer de piel.

302. `SAT_053_B200.json` · `13071`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B200.

   Original (inglés): There are samples of various organisms and tissues. It's creepy.

   Antes: Hay muestras de diversos organismos y tejidos.

   Ahora: Hay muestras de todo tipo de organismos y tejidos. Es espeluznante.

303. `SAT_055_B220.json` · `11061`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): I was waiting for you to ask. Turning on the light.

   Antes: Esperaba que me lo preguntaras, encendía la luz.

   Ahora: Estaba esperando a que me lo pidieras. Voy a encender la luz.

304. `SAT_055_B220.json` · `11333`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B220.

   Original (inglés): Damn it, I can't see a thing. It's pitch-black.

   Antes: No puedo ver nada, es muy negro.

   Ahora: Maldita sea, no veo nada. Está completamente a oscuras.

305. `SAT_055_B220.json` · `11551`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Randam Hajile (hombre) (por el vocativo; interpretación del texto).

   Contexto: Texto del banco B220.

   Original (inglés): Serves it right. That was quite a fireworks show, Randam.

   Antes: Fue un espectáculo de fuegos artificiales, Randam.

   Ahora: Se merecía eso. Menudos fuegos artificiales, Randam.

306. `SAT_055_B220.json` · `11733`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): I'll inject some nanomachines. Hold out your arm.

   Antes: Voy a inyectar algunas nanomáquinas.

   Ahora: Voy a inyectarte nanomáquinas. Extiende el brazo.

307. `SAT_055_B220.json` · `18717`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): Even if we go back, the wall is closed. We can't get through.

   Antes: Incluso si volvemos, la pared está cerrada.

   Ahora: Aunque volvamos, el muro está cerrado. No podemos pasar.

308. `SAT_055_B220.json` · `22002`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): I've scanned it. There are no traps, such as hidden pits.

   Antes: No hay trampas, como fosas ocultas.

   Ahora: Lo he escaneado. No hay trampas, como fosos ocultos.

309. `SAT_055_B220.json` · `30509`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): The tunnel seems to keep going.

   Antes: El túnel sigue adelante.

   Ahora: Parece que el túnel continúa.

310. `SAT_055_B220.json` · `31664`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): Nothing has changed. The Kobe Police and JUNKER have sealed this place off.

   Antes: La policía de Kobe y JUNKER han sellado este lugar.

   Ahora: Nada ha cambiado. La policía de Kobe y JUNKER han precintado el lugar.

311. `SAT_055_B220.json` · `33257`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B220.

   Original (inglés): It must mean something. I doubt they'd look at a fifty-year-old map for no reason.

   Antes: Dudo que miren un mapa de cincuenta años sin motivo.

   Ahora: Tiene que significar algo. Dudo que consulten un mapa de hace cincuenta años porque sí.

312. `SAT_055_B220.json` · `34195`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): The building is quarantined to prevent Snatcher infiltration. No one lives here now.

   Antes: El edificio está en cuarentena para evitar la infiltración de Snatcher.

   Ahora: El edificio está en cuarentena para impedir la infiltración de Snatchers. Ya no vive nadie aquí.

313. `SAT_055_B220.json` · `34486`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): It's an unlicensed taxi, but we have no choice. Let's get in.

   Antes: Es un taxi sin licencia, pero no tenemos otra opción.

   Ahora: Es un taxi sin licencia, pero no tenemos elección. Subamos.

314. `SAT_055_B220.json` · `34994`

   Habla / emisor: Conductor (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): Your destination's already decided. You're going to...

   Antes: Tu destino ya ha sido decidido.

   Ahora: Tu destino ya está decidido. Te vas a ir...

315. `SAT_055_B220.json` · `35054`

   Habla / emisor: Conductor (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B220.

   Original (inglés): Hell!

   Antes: ¡Diablos!

   Ahora: ¡Al infierno!

316. `SAT_056_B230.json` · `10695`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B230.

   Original (inglés): No luck. Nothing there.

   Antes: No hay suerte.

   Ahora: No hay suerte. No hay nada ahí.

317. `SAT_056_B230.json` · `11165`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B230.

   Original (inglés): He's wounded. There must be blood somewhere.

   Antes: Debe haber sangre en algún lugar.

   Ahora: Está herido. Tiene que haber sangre en alguna parte.

318. `SAT_057_B240.json` · `4275`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Forehead slit

   Antes: Abertura frontal

   Ahora: Ranura en la frente

319. `SAT_057_B240.json` · `5520`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B240.

   Original (inglés): How ironic. The destruction of the ozone layer actually helped humanity.

   Antes: La destrucción de la capa de ozono ayudó a la humanidad.

   Ahora: Qué ironía. La destrucción de la capa de ozono acabó ayudando a la humanidad.

320. `SAT_057_B240.json` · `7233`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B240.

   Original (inglés): The only confirmed Snow Cedar growth in the city is along the Ina River. It was removed elsewhere because it's dangerous.

   Antes: El único crecimiento confirmado de cedro de las nieves en la ciudad es a lo largo del río Ina.

   Ahora: En la ciudad solo se ha confirmado la presencia de cedro de las nieves junto al río Ina. En las demás zonas se eliminó por su peligrosidad.

321. `SAT_058_B250.json` · `6297`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): These are definitely Snow Cedars.

   Antes: Estos son sin duda Cedros de Nieve.

   Ahora: Estos son sin duda cedros de las nieves.

322. `SAT_058_B250.json` · `6788`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): What's wrong? Be brave.

   Antes: Sé valiente.

   Ahora: ¿Qué pasa? Ten valor.

323. `SAT_058_B250.json` · `10277`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B250.

   Original (inglés): Apparently. They wait here for their turn to snatch someone, kept inactive until then.

   Antes: Al parecer, esperan aquí su turno para secuestrar a alguien, se mantienen inactivos hasta entonces.

   Ahora: Al parecer, esperan aquí inactivos hasta que les llega el turno de suplantar a alguien.

324. `SAT_058_B250.json` · `10360`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): Efficient. But where do they do the snatching?

   Antes: Eficiente, pero ¿dónde hacen el secuestro?

   Ahora: Eficaz. Pero ¿dónde llevan a cabo las suplantaciones?

325. `SAT_058_B250.json` · `10592`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B250.

   Original (inglés): There are Snatchers inside, undergoing the snatching process.

   Antes: Hay Snatchers dentro, pasando por el proceso de extracción.

   Ahora: Dentro hay Snatchers en pleno proceso de suplantación.

326. `SAT_058_B250.json` · `11228`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B250.

   Original (inglés): A serious operation. Queen Hospital had nothing like this.

   Antes: El Hospital Queen no tenía nada como esto.

   Ahora: Unas instalaciones impresionantes. El Hospital Queen no tenía nada parecido.

327. `subs_B060.json` · `B060_f3_0`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Don't play dumb. Metal Gear sends me all the data.

   Antes: Metal Gear me envía todos los datos.

   Ahora: No te hagas el tonto. Metal Gear me envía todos los datos.

328. `subs_B060.json` · `B060_010`

   Habla / emisor: Napoleón (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): You a cop too? I don't trust you.

   Antes: ¿También eres policía?

   Ahora: ¿También eres policía? No me fío de ti.

329. `subs_B060.json` · `B060_001`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Hello, Jamie here. Oh, Gillian. How are you?

   Antes: Hola, soy Jamie. ¿Cómo estás?

   Ahora: Hola, soy Jamie. Ah, Gillian. ¿Cómo estás?

330. `subs_B070.json` · `B070_f3_0`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Don't play dumb. Metal Gear sends me all the data.

   Antes: Metal Gear me envía todos los datos.

   Ahora: No te hagas el tonto. Metal Gear me envía todos los datos.

331. `subs_B070.json` · `B070_010`

   Habla / emisor: Napoleón (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): You a cop too? I don't trust you.

   Antes: ¿También eres policía?

   Ahora: ¿También eres policía? No me fío de ti.

332. `subs_B070.json` · `B070_001`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Hello, Jamie here. Oh, Gillian. How are you?

   Antes: Hola, soy Jamie. ¿Cómo estás?

   Ahora: Hola, soy Jamie. Ah, Gillian. ¿Cómo estás?

333. `subs_B080.json` · `B080_f3_0`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Don't play dumb. Metal Gear sends me all the data.

   Antes: Metal Gear me envía todos los datos.

   Ahora: No te hagas el tonto. Metal Gear me envía todos los datos.

334. `subs_B080.json` · `B080_0_10b`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Metal Gear's data showed me what happened at the scene. I'm sorry about Gibson.

   Antes: Los datos de Metal Gear me mostraron lo que pasó en la escena.

   Ahora: Metal me ha mostrado lo ocurrido. Lamento lo de Gibson.

335. `subs_B0D0.json` · `B0D0_002`

   Habla / emisor: Napoleón (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Make it quick. If the Snatchers see me here, I'll be the next one they kill.

   Antes: Si los Snatchers me ven aquí, seré el próximo que maten.

   Ahora: Date prisa. Si los Snatchers me ven aquí, seré el próximo al que maten.

336. `subs_B0D0.json` · `B0D0_1041`

   Habla / emisor: Adivina (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): That's up to you. If you have no memories, make new ones.

   Antes: Si no tienes recuerdos, crea otros nuevos.

   Ahora: Depende de ti. Si no tienes recuerdos, crea otros nuevos.

337. `subs_B0D0.json` · `B0D0_1043`

   Habla / emisor: Adivina (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): You make your own future! Hmm? Next, please!

   Antes: ¡Crees tu propio futuro! ¡El siguiente, por favor!

   Ahora: ¡Tú creas tu propio futuro! ¿Eh? ¡El siguiente!

338. `subs_B0D0.json` · `B0D0_1050`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Everyone's retinal pattern is registered in Alphaville. Yours too, Gillian.

   Antes: El patrón de retina de todos está registrado en Alphaville.

   Ahora: Alphaville tiene registrada la retina de todos. También la tuya, Gillian.

339. `subs_B100.json` · `B100_002`

   Habla / emisor: Pandillero (Thug) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): What the hell? They're JUNKERs! JUNKERs? Get lost, cops! You don't belong here!

   Antes: ¿Qué diablos? ¡Son JUNKER! ¡Lárguense, policías! ¡No pertenecen aquí!

   Ahora: ¿Qué demonios? ¡Son JUNKER! ¿JUNKER? ¡Largo, polis! ¡Aquí no pintáis nada!

340. `subs_B110.json` · `B110_f16_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Iván Rodríguez (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): The nice men from Narcotics are coming. They will be here soon. Go cry to them.

   Antes: Los buenos hombres de Narcóticos están llegando. Pronto estarán aquí.

   Ahora: Los simpáticos de Narcóticos llegarán enseguida. Llórales a ellos.

341. `subs_B120.json` · `B120_f38_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Lisa Nielsen (mujer) / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Tough bastard. So this is a Snatcher.

   Antes: ¿Así que este es un Snatcher?

   Ahora: Qué cabrón más duro. Así que esto es un Snatcher.

342. `subs_B130.json` · `B130_r_08`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Regulations require your bounty hunter registration number. I'll verify it.

   Antes: Las regulaciones requieren su número de registro de cazador de recompensas.

   Ahora: El reglamento exige tu número de cazarrecompensas. Lo comprobaré.

343. `subs_B130.json` · `B130_r_17`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Randam Hajile (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): How do you know? I get it. You stole Gibson's information.

   Antes: Lo entiendo, le robaste la información a Gibson.

   Ahora: ¿Cómo lo sabes? Ya entiendo: le robaste la información a Gibson.

344. `subs_B130.json` · `B130_r_18`

   Habla / emisor: Randam Hajile (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Never mind that. With Gibson gone, I'll need you to do the work. That's how it is.

   Antes: Ahora que Gibson se ha ido, necesitaré que hagas el trabajo. Así son las cosas.

   Ahora: Eso da igual. Sin Gibson, tendrás que trabajar tú. Así son las cosas.

345. `subs_B130.json` · `B130_r_18b`

   Habla / emisor: Randam Hajile (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): You're the JUNKER. Anyway, Gibson seems to have found that hospital.

   Antes: De todos modos, Gibson parece haber encontrado ese hospital.

   Ahora: Tú eres el JUNKER. En fin, parece que Gibson encontró ese hospital.

346. `subs_B150.json` · `B150_f23_0`

   Habla / emisor: Harry Benson (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): There you are, Gillian. I've restored Little John's memory chip.

   Antes: He restaurado el chip de memoria de Little John.

   Ahora: Ah, Gillian. He restaurado el chip de memoria de Little John.

347. `subs_B170.json` · `B170_f14_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): An emergency call from headquarters. I'll put it through.

   Antes: Una llamada de emergencia de la sede.

   Ahora: Una llamada de emergencia del cuartel. Te la paso.

348. `subs_B170.json` · `B170_r_04b`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Gillian, we are almost at Queen Hospital. You could use some exercise.

   Antes: Gillian, estamos casi en el Hospital Queen.

   Ahora: Gillian, ya casi estamos en el Hospital Queen. Te vendrá bien hacer ejercicio.

349. `subs_B180.json` · `B180_j_00b`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): They built a large underground extension in 2030. That's right.

   Antes: Construyeron una extensión subterránea grande en 2030.

   Ahora: En 2030 construyeron una gran ampliación subterránea. Así es.

350. `subs_B180.json` · `B180_j_04`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): There's no doubt about it. Chin Shu Ho is servicing Snatchers underground.

   Antes: Sin duda, Chin Shu Ho está sirviendo a los Snatchers bajo tierra.

   Ahora: Sin duda, Chin Shu Ho repara a los Snatchers bajo tierra.

351. `subs_B180.json` · `B180_j_07`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Taking out this hospital will stop the Snatchers' advance. This is it, Metal.

   Antes: Eliminar este hospital detendrá el avance de los Snatchers.

   Ahora: Si acabamos con ese hospital, frenaremos su avance. ¡Es aquí, Metal!

352. `subs_B190.json` · `B190_f38_0`

   Habla / emisor: Napoleón (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): What do you mean, what's with it? I'm quitting. This work's too dangerous.

   Antes: Me voy, este trabajo es demasiado peligroso.

   Ahora: ¿Cómo que qué pasa? Lo dejo. Este trabajo es demasiado peligroso.

353. `subs_B190.json` · `B190_c4f62_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Gillian, hurry up and eat. We should go.

   Antes: Gillian, déjate de comer. Tenemos que irnos.

   Ahora: Gillian, acaba de comer deprisa. Tenemos que irnos.

354. `subs_B190.json` · `B190_c4f73_0`

   Habla / emisor: Adivina (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Quiet! Hnnnnngh! I have it.

   Antes: ¡Quieto, lo tengo!

   Ahora: ¡Silencio! ¡Hnnng! Ya lo tengo.

355. `subs_B1A0.json` · `B1A0_c5f50_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Ngh... aargh...

   Antes: ¿Qué es eso?

   Ahora: Ugh... ¡Aaah!

356. `subs_B1D0.json` · `B1D0_f2_0`

   Habla / emisor: Napoleón (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): My sneeze, huh? Want to know why they call me Napoleon?

   Antes: ¿Quieres saber por qué me llaman Napoleón?

   Ahora: ¿Mi estornudo? ¿Quieres saber por qué me llaman Napoleón?

357. `subs_B1D0.json` · `B1D0_f11_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Or our mechanic. His full name is Harry Benson.

   Antes: Su nombre completo es Harry Benson.

   Ahora: O nuestro mecánico. Su nombre completo es Harry Benson.

358. `subs_B1E0.json` · `B1E0_f45_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Look! There's paper stuck between the drawers. They're empty otherwise.

   Antes: Mira, hay papel atascado entre los cajones; de lo contrario, están vacíos.

   Ahora: ¡Mira! Hay un papel entre los cajones. Por lo demás, están vacíos.

359. `subs_B1E0.json` · `B1E0_f67_0`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Fine. Rock-paper-scissors it is. But can you play, Metal?

   Antes: Está bien. Al final, piedra-papel-tijera. Pero, ¿puedes jugar, Metal?

   Ahora: Vale, a piedra, papel o tijera. Pero ¿tú sabes jugar, Metal?

360. `subs_B1E0.json` · `B1E0_f74_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Wait, wait, wait! That round doesn't count. Gillian didn't play.

   Antes: Esa ronda no cuenta, Gillian no jugó.

   Ahora: ¡Espera, espera, espera! Esa no cuenta. Gillian no ha jugado.

361. `subs_B1F0.json` · `B1F0_f33_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Never mind that! Do something, Gillian!

   Antes: ¡No te preocupes, haz algo, Gillian!

   Ahora: ¡Olvídate de eso! ¡Haz algo, Gillian!

362. `subs_B1F0.json` · `B1F0_r_13`

   Habla / emisor: Randam Hajile (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Jump over here, Gillian! Hurry!

   Antes: ¡Salta hacia aquí, Gillian!

   Ahora: ¡Salta aquí, Gillian! ¡Deprisa!

363. `subs_B1F0.json` · `B1F0_j_00c`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): in 2030 to expand its underground facilities. That's right.

   Antes: En 2030 para ampliar sus instalaciones subterráneas.

   Ahora: En 2030, para ampliar las instalaciones subterráneas. Así es.

364. `subs_B1F0.json` · `B1F0_j_00e`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Underground construction is unusual in Neo Kobe. That's why there was a record.

   Antes: La construcción subterránea es inusual en Neo Kobe.

   Ahora: Construir bajo tierra es raro en Neo Kobe. Por eso quedó registrado.

365. `subs_B1F0.json` · `B1F0_j_07`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): If we hit this hospital, we can stop their advance. This is it, Metal.

   Antes: Si alcanzamos este hospital, podemos detener su avance.

   Ahora: Si acabamos con ese hospital, frenaremos su avance. ¡Es aquí, Metal!

366. `subs_B1F0.json` · `B1F0_j_10`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It's dangerous work, isn't it? I want you to come back safely.

   Antes: Es un trabajo peligroso, ¿verdad?

   Ahora: Es un trabajo peligroso, ¿verdad? Quiero que vuelvas sano y salvo.

367. `subs_B1F0.json` · `B1F0_j_20`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Are you going to leave it at that?

   Antes: ¿No lo hizo?

   Ahora: ¿Vas a dejarlo así?

368. `subs_B210.json` · `B200_c_00`

   Habla / emisor: Chin Shu Ho (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): That's far enough, JUNKER. Your detective game is over.

   Antes: Tu juego de detective ha terminado.

   Ahora: Hasta aquí has llegado, JUNKER. Se acabó tu juego de detectives.

369. `subs_B210.json` · `B200_c_01`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Chin Shu Ho (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It's them! Snatchers! Get them!

   Antes: ¡Son ellos, los Snatcher!

   Ahora: ¡Son ellos! ¡Snatchers! ¡A por ellos!

370. `subs_B210.json` · `B200_r_00`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Chin Shu Ho (hombre) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): My arm! My Blaster! My leg's been hit!

   Antes: ¡Mi brazo, mi bláster, me han alcanzado!

   Ahora: ¡Mi brazo! ¡Mi bláster! ¡Me han dado en la pierna!

371. `subs_B210.json` · `B200_r_32`

   Habla / emisor: Chin Shu Ho (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): The Chief and all of JUNKER are in our hands. This city too.

   Antes: El jefe y todo JUNKER están en nuestras manos.

   Ahora: El jefe y todo JUNKER están en nuestras manos. La ciudad también.

372. `subs_B210.json` · `B200_r_60c`

   Habla / emisor: Randam Hajile (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Call it a year-end show. My belt is packed with TNT-PX. Powerful stuff.

   Antes: Llámalo un espectáculo de fin de año. Mi cinturón está lleno de TNT-PX.

   Ahora: Mi función de fin de año: un cinturón lleno de TNT-PX. Potente, ¿eh?

373. `subs_B230.json` · `B230_f20`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I'll open it. Be careful. We don't know what's inside.

   Antes: Tenga cuidado, no sabemos lo que hay adentro.

   Ahora: Cuidado. No sabemos qué hay dentro. Voy a abrir.

374. `subs_B230.json` · `B230_f51`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): He's not getting away! He can't leave headquarters!

   Antes: ¡No puede salir del cuartel general!

   Ahora: ¡No se escapará! ¡No puede salir del cuartel!

375. `subs_B230.json` · `B230_f59`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Movement detected. He's in here.

   Antes: Se detectó movimiento.

   Ahora: Detecto movimiento. Está aquí dentro.

376. `subs_B230.json` · `B230_h_25b`

   Habla / emisor: Harry Benson (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I've never been good at telling people how I feel. That's it.

   Antes: Nunca he sido bueno para decirle a la gente lo que siento.

   Ahora: Nunca he sabido expresar lo que siento. Eso es todo.

377. `subs_B240.json` · `B240_f75`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Mika Slayton (mujer) / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Insane! In the 21st century?

   Antes: ¿En el siglo XXI?

   Ahora: ¡Qué locura! ¿En pleno siglo XXI?

378. `subs_B240.json` · `B240_c9f18`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Yes. Harry is your son, yours and Jamie's. DNA tests confirmed it.

   Antes: Sí, Harry es tu hijo, el tuyo y el de Jamie.

   Ahora: Sí. Harry es hijo tuyo y de Jamie. Lo confirma el ADN.

379. `subs_B240.json` · `B240_c9f50`

   Habla / emisor: Mika Slayton (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Moscow's cold, isn't it? It snows there in winter?

   Antes: Moscú tiene frío, ¿no es así?

   Ahora: En Moscú hace frío, ¿no? ¿Nieva allí en invierno?

380. `subs_B240.json` · `B240_c9f69`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Looks like our theory was right. Metal, show us where Jamie and I were rescued.

   Antes: Metal, muéstranos dónde Jamie y yo fuimos rescatados.

   Ahora: Teníamos razón. Metal, muéstranos dónde nos rescataron a Jamie y a mí.

381. `subs_B240.json` · `B240_c9f74`

   Habla / emisor: Mika Slayton (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): The Kremlin? The Snatcher said he was taking Jamie to the Kremlin!

   Antes: ¡El Snatcher dijo que iba a llevar a Jamie al Kremlin!

   Ahora: ¿El Kremlin? ¡El Snatcher dijo que iba a llevar a Jamie al Kremlin!

382. `subs_B240.json` · `B240_m_02`

   Habla / emisor: Mika Slayton (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I'm a JUNKER, too!

   Antes: ¡Yo también soy un JUNKER!

   Ahora: ¡Yo también soy una JUNKER!

383. `subs_B250.json` · `B250_c10f42b`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): After the deadline, I can't help you anymore. I'll have to take you into custody.

   Antes: Después de la fecha límite, no puedo ayudarte más.

   Ahora: Pasado el plazo no podré ayudarte. Tendré que detenerte.

384. `subs_B260.json` · `B260_c11f2`

   Habla / emisor: Elijah Madnar (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): You remember me? I am Elijah Madnar, Petrovich Madnar's only son. Elijah himself.

   Antes: ¿Me recuerdas? Soy Elijah Madnar, el único hijo de Petrovich Madnar.

   Ahora: ¿Me recuerdas? Elijah Madnar, único hijo de Petrovich. El propio Elijah.

385. `subs_B260.json` · `B260_c11f9b`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): from around the world to develop the Snatchers. Some were brought there by force.

   Antes: de todo el mundo para desarrollar a los Snatchers.

   Ahora: de todo el mundo para crear a los Snatchers. A algunos los llevaron a la fuerza.

386. `subs_B260.json` · `B260_c12f3`

   Habla / emisor: Elijah Madnar (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): That's when I learned you were a CIA agent, Gillian.

   Antes: Fue entonces cuando supe que eras una agente de la CIA, Gillian.

   Ahora: Fue entonces cuando supe que eras un agente de la CIA, Gillian.

387. `subs_B260.json` · `B260_c12f3cb`

   Habla / emisor: Elijah Madnar (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): over to your country's military. It was a cash deal with your government.

   Antes: Fue un trato en efectivo con su gobierno.

   Ahora: al ejército de tu país. Era un trato en efectivo con tu gobierno.

388. `subs_B260.json` · `B260_f12_0`

   Habla / emisor: Elijah Madnar (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Stop this madness! You'll destroy my research! You inferior analyzer!

   Antes: ¡Detengan esta locura! ¡Destruirán mi investigación!

   Ahora: ¡Para, analizador inferior! ¡Destruirás mi investigación con esta locura!

389. `subs_B260.json` · `B260_f35_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Five minutes, Gillian. The Tricycle's waiting outside. Get in it.

   Antes: Cinco minutos, Gillian, el triciclo está esperando afuera.

   Ahora: Cinco minutos, Gillian. El triciclo espera fuera. Sube.

390. `subs_B260.json` · `B260_f49_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): If you can, recover my remains, like Little John's.

   Antes: Si puedes, recupera mis restos, como el de Little John.

   Ahora: Si puedes, recupera mis restos, como los de Little John.

391. `subs_INTRO.json` · `INTRO_news_01`

   Habla / emisor: Narración o voz sin identificar en los metadatos.

   Se dirige a: Jugador o audiencia; sin destinatario individual confirmado.

   Contexto: Subtítulo; se han unido sus tarjetas para leer la frase completa.

   Original (inglés): The germ weapon under secret development there, Lucifer Alpha, leaked into the atmosphere. A biohazard.

   Antes: Lucifer Alfa, un arma biológica que allí se desarrollaba en secreto, escapó a la atmósfera.

   Ahora: Lucifer Alfa, el arma biológica que allí se desarrollaba en secreto, escapó a la atmósfera. Un desastre biológico.


## Registro de cambios de pistas, ritmo y contexto

«Antes» recoge la beta 5 previa a esta actualización; «Ahora» es el texto vigente. El original inglés procede de `ea70e9b`.

1. `SAT_034_B0D0.json` · `17779`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): "Search the house!"? No idea.

   Antes: ¿"Busca la casa"? Ni idea.

   Ahora: ¿"Busca en la casa"? Ni idea.

2. `SAT_034_B0D0.json` · `17916`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): "Search the house!" A riddle. Typical Gibson.

   Antes: ¿"Busca la casa"? Un acertijo típico de Gibson.

   Ahora: "Busca en la casa". Un acertijo típico de Gibson.

3. `SAT_034_B0D0.json` · `17971`

   Habla / emisor: Napoleón (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): "Search the house!" Whose house?

   Antes: "Buscan la casa!" ¿De quién casa?

   Ahora: "Busca en la casa". ¿En casa de quién?

4. `SAT_034_B0D0.json` · `20205`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0D0.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa "Registra la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

5. `SAT_032_B0B0.json` · `13803`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0B0.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa "Registra la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

6. `SAT_038_B110.json` · `20371`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B110.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa "Registra la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

7. `SAT_035_B0E0.json` · `19127`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0E0.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa "Registra la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

8. `SAT_033_B0C0.json` · `19934`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B0C0.

   Original (inglés): The note said to search the house. It meant Gibson's house.

   Antes: La nota decía que buscáramos la casa. Quería decir la casa de Gibson.

   Ahora: La nota decía "Busca en la casa". Se refería a la casa de Gibson.

9. `SAT_033_B0C0.json` · `29707`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0C0.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa "Registra la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

10. `SAT_039_B120.json` · `18959`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B120.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa "Registra la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

11. `SAT_047_B1A0.json` · `14145`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1A0.

   Original (inglés): So this is another thing Gibson meant by 'Search the house!'

   Antes: Así que esto es otra cosa que Gibson quería decir con "Busca la casa".

   Ahora: Así que esto también es lo que Gibson quería decir con "Busca en la casa".

12. `SAT_023_B020.json` · `9660`

   Habla / emisor: Interfaz o etiqueta; sin hablante.

   Se dirige a: Jugador; no es una intervención de un personaje.

   Contexto: Menú, rótulo o mensaje del sistema.

   Original (inglés): Feet

   Antes: Pies

   Ahora: Suelo

13. `SAT_023_B020.json` · `12732`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): Water is dripping from the sprinkler.

   Antes: El agua está goteando de la rociadora.

   Ahora: Gotea agua del rociador.

14. `SAT_023_B020.json` · `15397`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa ¡Busquen la casa!?

   Ahora: ¿Qué significa "Busca en la casa"?

15. `SAT_023_B020.json` · `18551`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B020.

   Original (inglés): "Search the house!" What does that mean?

   Antes: "Buscan la casa". ¿Qué significa eso?

   Ahora: "Busca en la casa". ¿Qué significa eso?

16. `SAT_049_B1C0.json` · `6286`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B1C0.

   Original (inglés): Jean did write, "Search the house."

   Antes: Jean sí escribió: "Búsquese la casa".

   Ahora: Jean escribió: "Busca en la casa".

17. `SAT_036_B0F0.json` · `13480`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B0F0.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa "Registra la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

18. `SAT_029_B080.json` · `14291`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): Solve the mystery of "Search the house!"

   Antes: Resuelve el misterio de "¡Registra la casa!".

   Ahora: Resuelve el misterio de "Busca en la casa".

19. `SAT_029_B080.json` · `40328`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B080.

   Original (inglés): What does "Search the house!" mean?

   Antes: ¿Qué significa "Registra la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

20. `SAT_027_B060.json` · `22419`

   Habla / emisor: Jamie Seed / Lorraine (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B060.

   Original (inglés): "Search the house!" What could that mean?

   Antes: ¿Qué podría significar eso?

   Ahora: "Busca en la casa". ¿Qué querrá decir?

21. `SAT_037_B100.json` · `31963`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B100.

   Original (inglés): What does 'Search the house!' mean?

   Antes: ¿Qué quiere decir "Buscar la casa"?

   Ahora: ¿Qué significa "Busca en la casa"?

22. `subs_B020.json` · `B020_036`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): A Snatcher?

   Antes: ¡Vamos a ver!

   Ahora: ¿Un Snatcher?

23. `subs_B020.json` · `B020_038a`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Wh-what's this?!

   Antes: ¡¿Qu-qué es esto?!

   Ahora: ¡¿Qu-qué es?!

24. `subs_B020.json` · `B020_038b`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): A time bomb!

   Antes: ¡Una bomba de tiempo!

   Ahora: ¡Bomba de relojería!

25. `subs_B020.json` · `B020_038`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): We have to get out! There's no time!

   Antes: Tenemos que salir, no hay tiempo.

   Ahora: ¡Fuera! ¡No hay tiempo!

26. `subs_B020.json` · `B020_039`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Let's get outside!

   Antes: ¡Vamos afuera!

   Ahora: ¡Salgamos!

27. `subs_B020.json` · `B020_042a`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): What's wrong? Hurry!

   Antes: ¿Qué pasa? ¡Apúrate!

   Ahora: ¿Qué pasa? ¡Corre!

28. `subs_B020.json` · `B020_041`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): My legs have given out.

   Antes: Mis piernas ya no responden.

   Ahora: Me fallan las piernas.

29. `subs_B020.json` · `B020_042`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Stop arguing! Run! It's going to blow!

   Antes: ¡Deja de discutir! ¡Corre! Va a explotar.

   Ahora: ¡No discutas! ¡Corre! ¡Va a estallar!

30. `subs_B020.json` · `B020_043`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It's no use. I can't move.

   Antes: No sirve de nada, no puedo moverme.

   Ahora: Es inútil. No me muevo.

31. `subs_B020.json` · `B020_044`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): You're a handful! Here!

   Antes: ¡Eres un problema! ¡Toma!

   Ahora: ¡Qué lata das! ¡Toma!

32. `subs_B020.json` · `B020_047a`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It's no use. I can't move.

   Antes: No sirve de nada, no puedo moverme.

   Ahora: Es inútil. No me muevo.

33. `subs_B020.json` · `B020_045`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Whew, that was a shock! My ears are ringing.

   Antes: Uf, eso fue un susto. Me zumban los oídos.

   Ahora: ¡Uf, qué susto! Me pitan los oídos.

34. `subs_B020.json` · `B020_048`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): It's all right. I've recorded all the evidence at the scene.

   Antes: Está bien, he grabado todas las pruebas en el lugar.

   Ahora: Tranquilo. He grabado todas las pruebas.

35. `subs_B020.json` · `B020_048b`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Let's head back to headquarters.

   Antes: Volvamos al cuartel general.

   Ahora: Volvamos a la sede.

36. `subs_B080.json` · `B080_0_00`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): We're back at JUNKER HQ.

   Antes: Estamos de vuelta en la sede de JUNKER.

   Ahora: Ya estamos en la sede de JUNKER.

37. `subs_B080.json` · `B080_0_02`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Going inside. We're at the front desk.

   Antes: Entramos, estamos en la recepción.

   Ahora: Entramos. Estamos en recepción.

38. `subs_B080.json` · `B080_0_04`

   Habla / emisor: Mika Slayton (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I heard about Jean, Gillian.

   Antes: He oído hablar de Jean, Gillian.

   Ahora: Sé lo de Jean, Gillian.

39. `subs_B080.json` · `B080_0_05`

   Habla / emisor: Gillian Seed (hombre) (campo speaker del subtítulo).

   Se dirige a: Mika Slayton (mujer) / Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): I'm sorry. I was too inexperienced.

   Antes: Lo siento, era demasiado inexperto.

   Ahora: Lo siento. Me faltó experiencia.

40. `subs_B080.json` · `B080_0_07`

   Habla / emisor: Mika Slayton (mujer) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre) (por el vocativo; interpretación del texto).

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): That's right, Gillian. It wasn't your fault. The Chief is waiting, Gillian.

   Antes: Es cierto, Gillian, no fue tu culpa, el jefe está esperando.

   Ahora: Sí, Gillian. No fue culpa tuya. El jefe te espera.

41. `subs_B080.json` · `B080_0_09`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): The Chief's office.

   Antes: La oficina del jefe.

   Ahora: El despacho del jefe.

42. `subs_B080.json` · `B080_0_10`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): A rough start to your new job, Seed. Well done.

   Antes: Un comienzo difícil para tu nuevo trabajo, Seed. Bien hecho.

   Ahora: Duro comienzo, Seed. Buen trabajo.

43. `subs_B080.json` · `B080_0_10b`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Metal Gear's data showed me what happened at the scene. I'm sorry about Gibson.

   Antes: Los datos de Metal Gear me mostraron lo ocurrido. Lamento lo de Gibson.

   Ahora: Metal me ha mostrado lo ocurrido. Lamento lo de Gibson.

44. `subs_B080.json` · `B080_0_10bb`

   Habla / emisor: Benson Cunningham, jefe de JUNKER (hombre) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Carry on for him too, Seed. You're the only one who can fight the Snatchers now.

   Antes: Lucha también por él, Seed. Solo tú puedes combatir ahora a los Snatchers.

   Ahora: Lucha también por él, Seed. Solo tú puedes combatir a los Snatchers.

45. `SAT_042_B150.json` · `28757`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Face to face? Does it mean a kiss?

   Antes: ¿Cara a cara? ¿Querrá decir un beso?

   Ahora: ¿"Face to Face"? ¿Cara a cara? ¿Querrá decir un beso?

46. `SAT_042_B150.json` · `28817`

   Habla / emisor: Mika Slayton (mujer) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B150.

   Original (inglés): Face to face? I think there's a picture like that somewhere in HQ.

   Antes: ¿Cara a cara? Creo que hay una foto así en alguna parte del cuartel general.

   Ahora: ¿"Face to Face"? Creo que hay una imagen así en algún lugar de la sede.

47. `SAT_043_B160.json` · `3875`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B160.

   Original (inglés): But look at the white space. Face to face!

   Antes: Pero mira el espacio blanco cara a cara.

   Ahora: ¡Pero mira el espacio en blanco! ¡Dos caras frente a frente!

48. `SAT_043_B160.json` · `3922`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B160.

   Original (inglés): Could this be the "Face to Face" from Harry's note?

   Antes: ¿Podría ser la "cara a cara" de la nota de Harry?

   Ahora: ¿Será el "Face to Face" de la nota de Harry?

49. `SAT_043_B160.json` · `6455`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B160.

   Original (inglés): Face to face?

   Antes: ¿Face to Face?

   Ahora: ¿"Face to Face"? ¿Cara a cara?

50. `SAT_043_B160.json` · `6784`

   Habla / emisor: Gillian Seed (hombre) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Metal Gear (robot; masculino) (inferido de las intervenciones próximas; por confirmar).

   Contexto: Texto del banco B160.

   Original (inglés): "Face to face" is the key. We'll have to search wherever that phrase brings to mind.

   Antes: "Cara a cara" es la clave. Tendremos que buscar dondequiera que esa frase nos lleve.

   Ahora: "Face to Face" es la clave. Pensemos qué lugares nos sugiere y busquemos allí.

51. `SAT_043_B160.json` · `6869`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B160.

   Original (inglés): Perhaps it means "Look for face to face," or "Pay attention to face to face."

   Antes: Tal vez signifique "Busca cara a cara" o "Presta atención a cara a cara".

   Ahora: Quizá "Face to Face" nos pida buscar dos caras enfrentadas o fijarnos en ellas.

52. `SAT_046_B190.json` · `5711`

   Habla / emisor: Metal Gear (robot; masculino) (rótulo del hablante en el guion de Saturn).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Texto del banco B190.

   Original (inglés): Oh! The letters Gr and als in that Great Meals sign are out. Now it says Eat Me!

   Antes: ¡Las letras Gr y Als en ese cartel de Grandes Comidas están fuera! Ahora dice: ¡Cómeme!

   Ahora: ¡Se han apagado "Gr" y "als" en "Great Meals"! Ahora pone "Eat Me": "Cómeme".

53. `subs_B210.json` · `B200_c7f61_0`

   Habla / emisor: Metal Gear (robot; masculino) (campo speaker del subtítulo).

   Se dirige a: Gillian Seed (hombre), inferido por el contexto; el destinatario no está codificado.

   Contexto: Subtítulo; se han unido sus tarjetas de una misma frase.

   Original (inglés): Harry must have realized and left the "Face to face" note.

   Antes: Harry debe haberse dado cuenta y dejar la nota "cara a cara".

   Ahora: Harry debió darse cuenta y dejar la nota "Face to Face".

