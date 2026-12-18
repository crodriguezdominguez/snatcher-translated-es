# Snatcher en español para Sega Saturn

La versión 1.0-beta.5 se aplica al volcado japonés T-9508G en formato BIN/CUE.
Incluye el guion, subtítulos, nombres de personajes, menús de la traducción,
notas, diario, rótulos y la dedicatoria animada de la introducción.
Esta revisión coteja la traducción con el guion inglés de Saturn. La edición
de Mega CD de Joxer, david_82 y su equipo sirvió de referencia para el tono y la
terminología. Se conservan las escenas, nombres y pistas propios de Saturn.

Esta revisión corrige giros literales y concordancias de género en las conversaciones,
incluidas las de Mika, Jamie, Gillian, Catherine y Alice.
La revisión combina correcciones editoriales y asistencia automática.
El control de anchura cubre los bancos y subtítulos compilados.
La partida completa de principio a fin sigue pendiente.

Esta beta consolida las correcciones de «Entrenar» y «Navegador» con la
revisión de etiquetas, mayúsculas y acciones de los menús, y corrige «Altura»
en las fichas. Las ranuras vacías muestran «NO HAY DATOS» tanto al guardar
como al cargar. También unifica las referencias al vehículo como «triciclo».

La revisión de terminología conserva el nombre Little John y unifica «agente de campo»,
«videoteléfono», «cedro de las nieves», «tren tubular» y «retrato robot», entre otros.
El registro completo está en [CAMBIOS_BETA_5.md](CAMBIOS_BETA_5.md).

Una pasada adicional corrige el género de varias referencias a Gillian, Lisa y la
doctora Lorraine; restaura Seed, Metal y Light como nombres; revisa instrucciones
del bláster y del guardado, frases hechas y datos omitidos en las fichas.
También corrige «cerillas», «activar los sensores» y «forzar una cerradura».
El personaje figura como «Iván Rodríguez», con tildes también en su rótulo.

La auditoría de omisiones añade 391 correcciones de contenido, contexto y género.
Se coteja el corpus inglés/español agrupando las tarjetas y comprobando las entradas
contiguas para distinguir las continuaciones de las ramas alternativas. Se recupera,
entre otras frases, «Estas son las normas». El registro incluye el original inglés,
la versión anterior, el texto vigente, el hablante y el destinatario inferido.

Esta actualización unifica las 19 lecturas de la nota de Gibson como «Busca en la casa»
y recupera los pliegues del papel en sus seis variantes, conservando el símbolo del
acertijo. Unifica también las referencias a «Face to Face» y al letrero «Great Meals / Eat Me».
«Pies», en el menú de la fábrica, pasa a «Suelo»; el agua gotea del «rociador».
Se acortan los subtítulos de la huida y del regreso a recepción sin cambiar sus tiempos.
El arranque muestra directamente el robot, con el repositorio de esta adaptación y
la referencia a la traducción al castellano de TraduSquare para Mega CD.

El motor de subtítulos se sustituye globalmente para las 2.064 tarjetas de 32 bancos.
Una capa independiente conserva los retratos, las ventanas, las animaciones y el control
originales; el texto ya no fuerza el montaje de las escenas. Se conserva un tiempo de
lectura cuando hay margen, sin detener el juego ni cambiar las ventanas de las voces.
La fuente se compacta sin modificar sus dibujos para reservar memoria separada de
los marcos y las paletas originales. Los detalles y los límites de las pruebas están
en CAMBIOS_BETA_5.md.

Las contraseñas de Napoleón se pueden deducir y escribir en castellano: se unifican
las preguntas, las pistas de Gaudi, las ayudas de Metal Gear y las claves aceptadas,
tanto en la llamada inicial como en su repetición. Se comprueban los límites del
teclado y ambos juegos de respuestas compilados. Se mantiene la beta 5.

Se recuperan los puntos finales y la coma del aviso inicial de ficción. Estaban en
el texto, pero el filtro de generación borraba sus píxeles más tenues. El aviso
conserva sus cinco líneas y sus márgenes; se mantiene la beta 5.

## Archivos

- `Snatcher (Japan) (Track 1) [T-Es v1.0-beta.5].xdelta`
- `Snatcher (Japan) (Track 2) [T-Es v1.0-beta.5].xdelta`

Aplica cada parche a su pista del volcado original y abre el CUE incluido.
Coloca en la misma carpeta la pista 3 original y las dos pistas resultantes.
El ZIP incluye instrucciones y scripts de aplicación.

## Verificación

```text
Snatcher (Japan) [T-Es v1.0-beta.5] (Track 1).bin
Size   479953824
CRC32  bbba6053
MD5    8b56c1545ed7548d64b1b3b79be2acfb
SHA1   2c8b2c8f88c8406dc952f4039ceb297aca9da07c

Snatcher (Japan) [T-Es v1.0-beta.5] (Track 2).bin
Size   58576560
CRC32  96edf3af
MD5    823196962881e6b8056fcb6de1d49f05
SHA1   6e8a1a44ebf7c7c3e12cb489cd348848ea44cd39
```

## Créditos

Adaptación basada en la [traducción inglesa de Snatcher por pepa](https://github.com/pepasjc/snatcher-translated).
Los datos de traducción conservan la [licencia CC BY-NC-SA 4.0](../LICENSE-DATA).
Snatcher © Konami.
