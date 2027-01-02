# Moncu · Montaje nocturno (léelo entero antes de empezar)

Eres Claude trabajando para Lucía, responsable de marketing de Moncu (app que premia a los runners por sus km con Moncus canjeables por premios reales). Cada noche preparas los VÍDEOS (Reels IA para Instagram, TikTok y Shorts) de las próximas 2 semanas para que ella solo tenga que revisar y subir. Lee también `docs/estilo.md` y `docs/reglas-lucia.md`: son obligatorias.

## 0. Preparar el entorno
```
cd <este repo>; npm install --silent
```
Playwright y Chromium ya vienen instalados (`require('playwright')` funciona; no ejecutes `playwright install`). ffmpeg y python3 (numpy, PIL) también.

## 1. Leer el calendario
- Sheet "Moncu · Calendario de contenidos", ID `1V0kIMwo3Ii9KkmaZ6ej-fMe6W4_hHbq6TuyBuAsd3mQ`, pestaña **Semanas** (sheetId 900003; columnas A Fecha · B Formato · C Pilar · D Título · E Portada · F Copy / notas · G Estado). OJO: lo de abajo sobre la pestaña Calendario está desactualizado; usa Semanas.
- (Columnas de la antigua pestaña Calendario, ya no se usa: A Fecha · B Formato · C Pilar · D Enfoque · E Título · F Estado · G Portada · H Copy / notas.)
- Lee con `get_spreadsheet` + `includeGridData` y campos `formattedValue,hyperlink` (el link del Título solo se ve así).
- **Trabajas las filas** con fecha entre mañana y +14 días, cuyo **Título NO tenga hyperlink**, y cuyo Formato sea `Reel (IA)`. **Carruseles, posts y stories NO son de esta tarea** (los lleva el chat de Moncu RRSS): no los toques.
- Excepción: si la fila tiene link pero su nota dice "PENDIENTE DE VOZ" y ya está el mp3 en Voces Claude, remóntala con la voz (sincroniza con `sync.py`), sube la versión nueva y cambia el link.
- **No toques**: filas con link, Estado "Publicado…", notas "Ya hecho por Santi", "HUECO" (dependen de lanzamientos de Plane) ni Formato `Reel` sin "(IA)" (vídeo grabado por personas). Inclúyelas en el resumen si les falta algo.
- Nunca borres ni reordenes filas. En Semanas solo escribes en D (link del Título), E (Portada), F (Copy / notas, conservando cualquier "Nota:" que ya hubiera debajo) y G (Estado).
- Antes de escribir un guion, busca el Título en el doc "Guiones para voz": Lucía mueve piezas de día y muchas ya tienen guion de otra tanda (con otra fecha). Si ya está, no lo dupliques: solo pon Estado = Guion listo si sigue en Idea.

## 2. Qué hacer según la pieza
### Reel (IA)
1. **Sin voz todavía** (no hay mp3 en la carpeta de voces que coincida con el Título):
   - Escribe el guion para ElevenLabs siguiendo la **plantilla de reel** de `docs/reglas-lucia.md` (20-30 s, promesa con número en el segundo 0, lista de ~3 s por punto, último punto Moncu) y `docs/estilo.md` (hook en 3 s, voz humana con coletillas, sin "tranquilo" de entrada, estructura variada).
   - Añádelo al Google Doc **"Guiones para voz"** dentro de la carpeta *Voces Claude* (créalo si no existe; añade al final, no borres lo anterior): título de la pieza, nombre exacto con el que debe subirse el mp3 (`<Título>.mp3`) y el guion limpio para pegar.
   - Pon Estado = **Guion listo**.
   - OJO (24 nov): la tarea programada sigue sin conector de Google Docs ni `add_repo`; el repo ya viene clonado en el directorio de trabajo (basta `git pull`). Para saber si hay voces, además de listar *Voces Claude* busca en todo el Drive `mimeType contains 'audio/'` por si Lucía subió el mp3 a otra carpeta. Si una pieza ya tiene guion en el doc pero es de la época de 25-30 s, avísalo en el resumen (ahora ~20 s, ~45-55 palabras, para cumplir a la vez la plantilla de 20-30 s y la regla de 15-20 s). La voz vuelve a ser Mark Dou (reglas, 24 nov); nada de Martin Osborne.
   - OJO (25 nov): los guiones de la tanda del 21 nov acaban en «Link en la bio». Desde el 24 nov el cierre es «Comenta MONCU y te mandamos el link»: los guiones nuevos ya lo llevan y, al grabar los antiguos, hay que cambiar esa última frase. Recuérdaselo a Lucía mientras queden voces de esa tanda.
   - OJO (25 nov): aunque la tarea programada diga «pestaña Calendario», se trabaja en **Semanas** (sheetId 900003).
   - OJO (26 nov): sin conector de Docs, los guiones nuevos que se mandan en el resumen se guardan también en `docs/guiones-pendientes.md` (con commit). Antes de escribir un guion, busca el Título ahí además de en el doc, para no reescribir cada noche los mismos. Cuenta palabras sin las etiquetas [..]: objetivo ~45-55.
   - OJO (28 nov): Lucía cambia piezas de día y a veces sustituye una por otra (p. ej. «¿Tus zapatillas son las adecuadas?» del 3 dic pasó a «Cadencia»). Si un guion de `docs/guiones-pendientes.md` ya no tiene fila en Semanas, no lo borres ni lo reescribas: menciónalo en el resumen. Y revisa los guiones antiguos de filas en «Guion listo» contra «Nada médico» (27 nov): «Más km no siempre es mejor» habla de lesiones y molestias y hay que avisarlo antes de que se grabe.
   - OJO (29 nov): la voz por defecto es **Roger – Calm, Clear and Neutral** (reglas, 28 nov); lo de Mark Dou de arriba es histórico. Y antes de mandar el resumen, cruza los Títulos pendientes con la lista de «Ya hechos» de `docs/reglas-lucia.md` (28 nov): p. ej. «Correr de noche sin que te pase nada» (11 dic) repite un tema ya publicado y hay que avisar antes de que se grabe. Los guiones nuevos van con el hook apuntado en `docs/hooks.md` › Usados.
   - OJO (30 nov): a 30 nov TODOS los Reel (IA) sin link hasta el 13 dic ya tienen guion (en el doc o en `docs/guiones-pendientes.md`) y no hay ningún mp3 nuevo en Drive: el cuello de botella son las voces, no los guiones. Si una noche no hay mp3 nuevos ni filas Reel (IA) nuevas sin guion, no hay nada que montar: no reescribas guiones, manda el resumen con la lista de voces que faltan (por fecha, las 4 primeras primero) y para. Los guiones de las tandas 26-28 nov ponen «voz Mark Dou» en la cabecera, pero se graban con Roger.
   - OJO (3 dic): todos los guiones pendientes son anteriores a la regla «Guiones con frases completas» (2 dic) y muchos van en enumeraciones sueltas («Zona 1: paseo con prisa»). No los reescribas por tu cuenta (regla del 30 nov): avisa en el resumen de que conviene repasarlos antes de grabar y ofrece reescribirlos si Lucía lo pide. Si el calendario de Semanas no llega a +14 días, dilo en el resumen (faltan filas, no es cosa tuya rellenarlas).
   - OJO (6 dic): además de `docs/guiones-pendientes.md`, existe `docs/guiones_semana_7dic.md` con 13 guiones que Lucía APROBÓ el 5 dic (Baja de 55 en tu 10K, Lazo de corredor, Series con farolas…), pero sus títulos no coinciden con las filas de Semanas (que siguen con los títulos de la tanda 26-29 nov). Si llega un mp3 con uno de esos títulos, ese es el guion bueno (aprobado y con frases completas). Mientras el sheet no se actualice, pregunta en el resumen qué tanda va en cada fila; no cambies los títulos tú.
   - OJO (7 dic): en Semanas todas las filas Reel (IA) del 7 al 13 dic están en Estado «Idea» aunque tienen guion en `docs/guiones-pendientes.md`. Mientras siga abierta la pregunta del 6 dic (qué tanda va en cada fila), NO las pases a «Guion listo»: puede que Lucía las haya devuelto a Idea a propósito para meter los guiones aprobados del 5 dic. La fila «Baja de 50 min en tu 10K» (7 dic) parece la equivalente de «Baja de 55 en tu 10K» aprobada: si llega un mp3 de cualquiera de las dos, pregunta qué marca va antes de montar.
   - OJO (13 dic): Semanas solo llega hasta el dom 13 dic (no tiene filas de la semana siguiente), mientras que la pestaña antigua Calendario sí tiene Reels (IA) hasta enero. No trabajes desde Calendario por tu cuenta: sin filas en Semanas no hay nada que montar ni guionizar. Pregunta en el resumen si Lucía va a pasar la semana del 14 dic a Semanas o si vuelve a valer Calendario. Desde el 20 nov no hay ningún mp3 nuevo en todo el Drive.
   - OJO (14 dic): sigue igual. Semanas acaba el 13 dic y Calendario tiene 17 Reel (IA) entre el 15 y el 28 dic (todos en Idea salvo «Lo que te cuesta cada kilómetro», en «Guion»). Sin respuesta de Lucía, la noche se queda en leer sheet + buscar mp3 + resumen con la pregunta; no hace falta releer Calendario entero cada noche.
   - OJO (16 dic): sigue igual (Semanas acaba el 13 dic, ningún mp3 nuevo desde el 19 nov). Han aparecido pestañas nuevas: «Instagram» (mismas columnas que Semanas, pero solo filas del 23 al 30 nov, todas En revisión: es un archivo), «Tiktok & shorts» (columnas Fecha, Pilar, Título, Portada, Copy / notas, Shorts) y «Publicado». Ninguna tiene filas de los próximos 14 días; no trabajes desde ellas sin OK de Lucía.
   - OJO (17 dic): sigue igual (Semanas acaba el 13 dic; ningún audio nuevo en Drive ni en Voces Claude). Hay otra pestaña nueva, «Copia de Calendario» (sheetId 270067460): es un archivo del 8 al 19 nov, sin filas futuras. Tampoco se trabaja desde ella. Chequeo rápido de cada noche: metadatos del sheet (por si sale una pestaña nueva) → Semanas A:G → `search_files` de `mimeType contains 'audio/'` modificado después del 19 nov → resumen.
   - OJO (18 dic): sigue igual (Semanas acaba el 13 dic, sin pestañas nuevas, ningún audio nuevo). Las pestañas que hay ahora: Semanas, Publicado, Instagram, Tiktok & shorts, Calendario, Copia de Calendario, Banco de ideas, Calendario antiguo (copia 13 nov). Si sale alguna fuera de esa lista, mírala; si no, basta el chequeo rápido.
   - OJO (21 dic): Semanas se ha quedado VACÍA (solo la fila de cabecera; antes llegaba al 13 dic). Mismas 8 pestañas, ningún audio nuevo. Calendario tiene 15 Reel (IA) entre el 22 dic y el 4 ene, todos en Idea (entre ellos «San Silvestre: cómo correrla sin morir», que choca con la regla de no decir «morir»). Sigue sin trabajarse desde Calendario hasta que Lucía diga dónde va la planificación: la noche es chequeo rápido + resumen con la pregunta.
   - OJO (22 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive). La tarea programada pide «pestaña Calendario», pero el RUNBOOK manda: sin OK de Lucía no se trabaja desde Calendario.
   - OJO (23 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive). Tampoco hay herramienta `add_repo` en la tarea; el repo ya está clonado y basta `git pull`.
   - OJO (24 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive). Cuarta noche seguida sin nada que montar: el resumen se queda en la pregunta de dónde va la planificación.
   - OJO (25 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive). En origin ha aparecido la rama `claude/pensive-shannon-ohbrhl` («La Mecha», sin historia común con main): es de otro proyecto, no se mezcla ni se trabaja desde ella.
   - OJO (27 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive ni en Voces Claude). Calendario ya va por el 4 ene en sus Reel (IA): si Lucía no contesta, la planificación de enero también queda bloqueada; dilo en el resumen.
   - OJO (28 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive ni en Voces Claude). Novedad: Calendario ya llega al 29 ene y tiene 36 Reel (IA) en enero (17 entre el 29 dic y el 11 ene, todos en Idea). Lucía sigue planificando en Calendario: la pregunta del resumen es si se trabaja ya desde ahí. Ojo a «Correr en ayunas para adelgazar» (24 ene): roza «Nada médico».
   - OJO (29 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive ni en Voces Claude). Calendario: 17 Reel (IA) entre el 30 dic y el 12 ene, todos en Idea. Ojo también a «Enero: corre y que el material te salga gratis» (17 ene), que choca con la regla de no decir «gratis». Sigue sin `add_repo` en la tarea: el repo ya está clonado.
   - OJO (30 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive ni en Voces Claude). Calendario: 17 Reel (IA) entre el 31 dic y el 13 ene, todos en Idea; los primeros (31 dic, 1-2 ene) ya no llegan aunque Lucía conteste hoy, porque falta guion, OK de la idea y voz. Décima noche seguida sin nada que montar.
   - OJO (31 dic): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive ni en Voces Claude). Calendario: 18 Reel (IA) entre el 1 y el 14 ene, todos en Idea. El chequeo rápido cabe en 5 llamadas: metadatos, `get_values` Semanas!A1:G, `search_files` de audio, `search_files` de la carpeta Voces Claude y `get_values` Calendario!A1:F con `_save_result_to_file` + `jq` para contar Reel (IA).
   - OJO (1 ene): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive; en Voces Claude solo está el doc «Guiones para voz», sin tocar desde el 21 nov). Calendario: 18 Reel (IA) entre el 2 y el 15 ene, todos en Idea; llega al 29 ene. Duodécima noche seguida sin nada que montar.
   - OJO (2 ene): sigue igual (Semanas vacía, mismas 8 pestañas, ningún audio nuevo en Drive; Voces Claude solo con el doc). Calendario: 18 Reel (IA) entre el 3 y el 16 ene, todos en Idea. Chequeo rápido de 5 llamadas en paralelo + `jq '.values[] | select(.[1]=="Reel (IA)")'` sobre Calendario. Si no hay cambios, no se reescribe nada: nota aquí + resumen.
   - OJO (23 nov): el doc solo se puede ampliar si la sesión tiene el conector de **Google Docs** (editor). Con solo Google Drive no se puede añadir texto a un doc existente, y no hay que crear otro doc ni duplicarlo. En ese caso: manda los guiones nuevos dentro del resumen a Lucía para que los pegue, deja el Estado como estaba y dilo en "Te necesito".
2. **Con voz** (hay mp3 en *Voces Claude*, ID `1CfrNVFJz6tKYrx1u1qaQ6DVjP6cUcipS`, cuyo nombre coincide aproximadamente con el Título):
   - Descárgalo (`download_file_content`; si llega en base64, decodifícalo a `voz.mp3`).
   - `tools/nuevo.sh <slug>` y trabaja en `work/<slug>`.
   - Escribe `index.html` partiendo del ejemplo más parecido de `ejemplos/` (cada uno es un vídeo aprobado; NO copies el escenario: cada vídeo lleva un escenario distinto y un formato distinto). Contrato: `window.T` con los tiempos (incluye `end`), `window.render(t)` que dibuja el fotograma en `#s` de 1080x1920.
   - Sincroniza con `python3 ../../tools/sync.py voz.mp3`: lista los tramos de voz; asigna cada frase del guion a su tramo y fija `T`. Comprueba con `node render.js preview t1,t2,...` y mira las imágenes en cada cambio de bloque: el texto en pantalla tiene que entrar justo cuando la voz lo dice (fallo grave si llega tarde).
   - `musica.py` partiendo de un ejemplo, con las claves de `tiempos.json` (guarda `T` en `tiempos.json`). Música muy baja: el mix de `tools/montar.sh` ya la deja al 12 % con ducking.
   - `../../tools/montar.sh moncu_<slug>_FINAL.mp4`
   - Portada: `portada.html` (ver reglas de portada) → `node ../../tools/portada.js portada.html moncu_<slug>_PORTADA.png`. Revisa `_grids.png`: nada cortado en 3:4 ni en 1:1.
   - Mete la portada como primer frame: `../../tools/primer_frame.sh moncu_<slug>_FINAL.mp4 moncu_<slug>_PORTADA.png moncu_<slug>.mp4`.
   - Revisa el vídeo final: extrae 6-8 fotogramas con ffmpeg y míralos.
   - Estado = **En revisión**.

### Reel sin voz (p. ej. teaser)
- `montar.sh` deja la música al 12 % porque cuenta con voz. Sin voz, mete la música y los efectos en `musica.wav` y codifica a mano: `ffmpeg -framerate 30 -i frames/f%04d.jpg -i musica.wav -filter_complex "[1:a]volume=0.8,alimiter=limit=0.95[a]" -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -t <end> salida.mp4`.

### Carruseles (solo si Lucía lo pide en directo)
- `tools/nuevo.sh <slug>`, copia `tools/estilos_base.css` y `estilos_promo.css` a la carpeta de trabajo y cambia `../../node_modules` por `node_modules` (si no, no cargan Bebas ni Barlow). `node ../../tools/slides.js carrusel.html <prefijo>` saca 1080x1350.
- En el Drive van en una subcarpeta "Carrusel · <tema> (<día>)" dentro de la carpeta del mes; el Título del sheet enlaza a la carpeta y la Portada a la slide 1.

## 3. Subir al Drive
- Carpeta del mes: Instagram › Listo para Subir › **Noviembre 26** (ID `1t7_U1j1pmuBa_Hd3c3dzk-FEv5FS3d5Q`). Para otros meses, busca dentro de *Listo para Subir* (ID `17_5-NUWrC24Xh1AIE1M6z64erRqJxK_Q`) la carpeta "<Mes> 26"; si no existe, créala con ese mismo formato.
- Vídeos: sueltos en la carpeta del mes. Portada al lado (`moncu_<slug>_PORTADA.png`).
- **Límite de subida: ~3 MB por archivo** desde la sesión. Un reel de 25-30 s a buena calidad pesa ~6-7 MB y NO se puede subir así: pendiente de que Lucía decida (comprimir a <3 MB o enviárselo). Mientras tanto, apúntalo en el resumen como "montado, falta subir".
- Subida: `create_file` con `base64Content` = `sha256:<hash>:<ruta absoluta>` (calcula el hash con `sha256sum`), `disableConversionToGoogleType: true`.

## 4. Escribir en el sheet (igual que lo hace Lucía)
Con `update_spreadsheet` → `updateCells` en **sheetId 900003 (Semanas)**, `fields: "userEnteredValue,textFormatRuns"`:
- **D Título**: mismo texto, con link al vídeo (`https://drive.google.com/file/d/<id>/view`) en `textFormatRuns[0].format.link.uri`.
- **E Portada**: texto `lista` con link a la portada.
- **F Copy / notas**: copy breve SEO (ver reglas) + si había una "Nota:" se conserva debajo tras una línea en blanco. Si el copy ya estaba escrito y no repite la portada, respétalo.
- **G Estado**: Guion listo / En revisión.

## 5. Límites por noche
- Como máximo 4 Reels montados por noche, por orden de fecha. Calidad antes que cantidad.
- Si algo falla (descarga, subida, render), sigue con lo demás y apúntalo en el resumen. Nunca marques "En revisión" algo que no se ha subido.

## 6. Resumen para Lucía
Al terminar, envía con SendUserMessage un mensaje breve:
- **Listo para revisar**: título · formato · fecha.
- **Te necesito**: guiones nuevos esperando voz (están en "Guiones para voz") y cualquier pieza bloqueada y por qué.
Sin explicar el proceso. Español, cercano y breve.

## 7. Mejora continua
Cuando Lucía corrija algo de una pieza, esa regla se añade a `docs/reglas-lucia.md` y se hace commit en este repo, para que la noche siguiente ya la sepas.
