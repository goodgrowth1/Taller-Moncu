# Instagram → TikTok (y más adelante Shorts)

Lucía (23 nov 2026): todo reel que se publique en Instagram tiene que acabar también en TikTok, sin que ella tenga que apuntarlo en el sheet. Lo hace Claude solo. **Excepción: sorteos o vídeos de un evento concreto (p. ej. Behobia): preguntar antes a Lucía.**
YouTube Shorts: la cuenta aún no está activa. Cuando lo esté, subir allí los que mejor funcionen en TikTok, manteniendo la continuidad.

## Cómo
- Metricool, marca `8302615` (Instagram y TikTok: moncu_es), zona horaria Europe/Madrid.
- Qué hay publicado: `getAnalyticsDataByMetrics` con IGRE02, IGRE03, IGRE06, IGRE23 (Instagram reels) y TKPO02, TKPO05, TKPO03, TKPO07 (TikTok). Un reel está "subido" si el texto o el tema coincide con un vídeo de TikTok. Mira también `getScheduledPosts` para no programar dos veces.
- El vídeo sale del Drive (link del Título en el sheet o búsqueda por nombre). Metricool (plan gratis) no puede vincular Drive, así que: **copia el vídeo con `copy_file` a la carpeta "TikTok copias con enlace (no tocar)" (ID `12PcmLRPJUOjqAQXAGDf3-9OJhpqcjAIc`, compartida como cualquiera con el enlace) con nombre `tt_<tema>.mp4`** y pasa a Metricool el link de la copia. Los originales se quedan privados. Funciona también con los vídeos de Santi.
- `createScheduledPost` con `providers:[{"network":"tiktok"}]`, `tiktokData.title` obligatorio (frase corta del vídeo), texto = copy de Instagram.
- Ritmo: 2 al día, a las 13:30 y a las 20:30, empezando por los que más views tuvieron en Instagram. Lo nuevo de Instagram, al día siguiente.

## Límites y estado (23 nov, noche)
- Antes de programar, mirar el final: el logo del cierre tiene que ser la cara del mono, nunca la palabra MONCU.
- Límites del conector: Drive solo descarga archivos de menos de 10 MB y solo se suben archivos de menos de ~3,1 MB (comprimir con crf 28 y tune animation si hace falta).
- Lado (ahora 29 nov 20:30), Rodilla, Sales a tope y Fuerza se quedaron en BORRADOR en Metricool (llevan la marca de agua MONCU pequeña y el sistema no dejó volver a activarlos desde aquí). Lucía puede activarlos en Metricool o pedírmelo. El resto sigue programado.

## Programado el 23 nov 2026 (Metricool, TikTok)
- 23 nov 20:30 ¿De qué lado corres tú?
- 24 nov 13:30 Correr lento · 20:30 6 trucos para ahorrar
- 25 nov 13:30 Carbono · 20:30 El ticket del runner
- 26 nov 13:30 Rodilla km 8 · 20:30 El jueves
- 27 nov 13:30 3 trucos ganas de correr · 20:30 Sales a tope
- 28 nov 13:30 Fuerza vs estirar · 20:30 Periostitis

## Revisión 24 nov 2026 (mañana)
- En Instagram no hay reels nuevos desde el 21 nov. Todo lo del 9 al 21 nov está publicado, programado o en borrador en TikTok, salvo los pendientes de abajo. No se ha programado nada.
- Borradores sin tocar: Lado 29 nov 20:30, Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30.

## Revisión 25 nov 2026 (mañana)
- Programado: «Baja de 25 min en tu 5K» (IG 23 nov, 4797 views) para el 29 nov 13:30. Copia `tt_baja25_5k.mp4` (ID `1UUTQ0tmYqnXEd4FPHgwQ59U8Wi1w9_jP`). Final comprobado: cara del mono y «LINK EN LA BIO», sin la palabra MONCU.
- 24 nov 13:30 Correr lento y 20:30 6 trucos: publicados en TikTok.
- Borradores sin tocar: Lado 29 nov 20:30, Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30.
- Calendario TikTok lleno hasta el 29 nov. Primer hueco libre: 30 nov 13:30.

## Revisión 26 nov 2026 (mañana)
- Programado: «Gemelos siempre cargados» (IG 25 nov, 317 views) para el 30 nov 13:30. Copia `tt_gemelos.mp4` (ID `1QCi7_52UcjNmjMBaRPSszrMllTgbIFhI`). Final comprobado: cara del mono y «GUÁRDALO», sin la palabra MONCU.
- 25 nov Carbono y Ticket: ya no están en la cola, se dan por publicados.
- Borradores sin tocar: Lado 29 nov 20:30, Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30.
- Calendario TikTok lleno hasta el 30 nov 13:30. Primer hueco libre: 30 nov 20:30.

## Revisión 27 nov 2026 (mañana)
- Programado: «Correr con frío» (IG 26 nov, 5272 views) para hoy 27 nov 13:30. Copia `tt_correr_con_frio.mp4` (ID `1iUFSmW5RV9FTb2sEqM0lNbETIKALXSJi`), original `¿Qué te pones para correr con 4 grados?.mp4`. Final comprobado: cara del mono y «GUÁRDALO», sin la palabra MONCU.
- Programado: «¿Cuántos km llevan tus zapatillas?» (IG 26 nov, 1799 views) para el 29 nov 13:30. Copia `tt_km_zapatillas.mp4` (ID `1_8taZYOiDq86HhLMEQxbeur4z-MpqMti`). Final comprobado: cara del mono y «ENVÍASELO», sin la palabra MONCU.
- 26 nov 20:30 El jueves: publicado en TikTok.
- Alguien (cuenta info@moncu.es) reprogramó esta mañana a las 7:20, con portada propia: 3 trucos 27 nov 18:00, Periostitis 28 nov 20:00, Baja de 25 29 nov 18:00 y Gemelos 30 nov 18:00. No se ha tocado.
- Borradores sin tocar: Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30, Lado 29 nov 20:30. Rodilla (26 nov 13:30) sigue en borrador con fecha pasada, no se publicó.
- Cola TikTok: 27 nov 13:30 y 18:00, 28 nov 20:00, 29 nov 13:30 y 18:00, 30 nov 18:00. Huecos libres: 30 nov 13:30, y desde el 1 dic.

## Revisión 28 nov 2026 (mañana)
- En Instagram no hay reels nuevos desde el 26 nov. Todo está publicado, programado o en borrador en TikTok, salvo los pendientes de abajo. No se ha programado nada.
- 27 nov 13:30 Correr con frío y 18:00 3 trucos: publicados en TikTok.
- Borradores sin tocar: Sales a tope 27 nov 20:30 y Fuerza 28 nov 13:30 (fechas pasadas, no se publicaron), Lado 29 nov 20:30.
- Cola TikTok: 28 nov 20:00 Periostitis, 29 nov 13:30 Km zapatillas y 18:00 Baja de 25, 30 nov 18:00 Gemelos. Huecos libres: 30 nov 13:30 y 20:30, y desde el 1 dic.

## Revisión 29 nov 2026 (mañana)
- Programado: «¿Siempre llegas el último?» (IG 28 nov 22:06, «Correr no va de ser el más rápido», 1424 views) para el 30 nov 13:30. Copia `tt_siempre_llegas_el_ultimo.mp4` (ID `13BBvJfsdQFYRtE05P3rgXi43ryK2duRk`), original `moncu_siempre_llegas_el_ultimo.mp4`. Final comprobado: cara del mono y «ENVÍASELO al que siempre llega el último», sin la palabra MONCU.
- 28 nov 20:00 Periostitis: publicado en TikTok.
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30 y Fuerza 28 nov 13:30 (fechas pasadas, no se publicaron), Lado 29 nov 20:30.
- Cola TikTok: 29 nov 13:30 Km zapatillas y 18:00 Baja de 25, 30 nov 13:30 Siempre el último y 18:00 Gemelos. Huecos libres: 30 nov 20:30, y desde el 1 dic.

## Revisión 30 nov 2026 (mañana)
- En Instagram no hay reels nuevos desde el 28 nov («Correr no va de ser el más rápido», ya programado). Todo está publicado, programado o en borrador en TikTok, salvo los pendientes de abajo. No se ha programado nada.
- 29 nov 13:30 Km zapatillas y 18:00 Baja de 25: publicados en TikTok.
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: hoy 30 nov 13:30 Siempre el último y 18:00 Gemelos. Nada programado desde el 1 dic: huecos libres 30 nov 20:30 y todos los del 1 al 14 dic.

## Revisión 1 dic 2026 (mañana)
- Programado: «Rompe la barrera de los 5km» (IG 29 nov 11:04, 1538 views) para hoy 1 dic 13:30, título TikTok «¿Atascado en los 5 km?». Copia `tt_de_5_a_10_km.mp4` (ID `1ib9-QoKpUCXHJVJYH1pBpIWKHQjNT_Zi`), original `moncu_de_5_a_10_km.mp4` (ID `1QgULaIY0WMFiGFUIan2uSu1DBhN6cfuH`, no está enlazado en el sheet; coincide por contenido: de 5 a 10 km y cierre «GUÁRDALO y empieza esta semana»). Final comprobado: cara del mono y «GUÁRDALO», sin la palabra MONCU.
- 30 nov 13:30 Siempre el último y 18:00 Gemelos: publicados en TikTok.
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: 1 dic 13:30 De 5 a 10 km. Huecos libres: 1 dic 20:30 y todos los del 2 al 14 dic.

## Revisión 2 dic 2026 (mañana)
- Programado: «Tienes más datos que un pro y no los usas» (IG 30 nov 17:05, 994 views) para hoy 2 dic 13:30. Copia `tt_mas_datos_que_un_pro.mp4` (ID `1dqkOJULmo9KF9I5w8ZjUzWkAgh6xCTwz`), original `moncu_mas_datos_que_un_pro.mp4` (ID `1kUKJ88YaSiWaI7lEUyTC-YAtX5H5VrcU`, no está en el sheet, encontrado por nombre). Final comprobado: cara del mono y «GUÁRDALO y abre tu reloj», sin la palabra MONCU.
- 1 dic 13:30 De 5 a 10 km: publicado en TikTok.
- En Instagram no hay más reels nuevos (el del 1 dic «Diciembre sin excusas» sigue en revisión en el sheet, no publicado).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: 2 dic 13:30 Más datos que un pro. Huecos libres: 2 dic 20:30 y todos los del 3 al 14 dic.

## Revisión 3 dic 2026 (mañana)
- Programado: «Todo el mundo va a empezar a correr en enero» (IG 1 dic 15:05, reto de diciembre, 495 views) para hoy 3 dic 13:30, título TikTok «Todos empiezan en enero». Copia `tt_diciembre_sin_excusas.mp4` (ID `1LxAIp_yk7T15tTQTrgN97ymcO1bFBVpk`), original `moncu_diciembre_sin_excusas.mp4` (ID `1vZQ0JYI6Cdjo5Vk3CjSGN-wbsJsLmcfS`, no está en el sheet; coincide por contenido: reto diciembre, 3 salidas por semana, 13 entrenos). Final comprobado: cara del mono y «GUÁRDALO y empieza hoy», sin la palabra MONCU.
- 2 dic 13:30 Más datos que un pro: publicado en TikTok.
- No programado: «Se acabó el Black Friday y las marcas vuelven a sus precios» (IG 1 dic 19:05, Cyber Monday, 280 views). Promo con fecha (Black Friday/Cyber Monday) y no se encuentra el vídeo en el Drive (solo la story `moncu_story_cyber_monday_sorteo_garmin.png`). Ver pendientes.
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: 3 dic 13:30 Todos empiezan en enero. Huecos libres: 3 dic 20:30 y todos los del 4 al 14 dic.

## Revisión 4 dic 2026 (mañana)
- No programado: «Si el pie te cae por delante del cuerpo, frenas en cada paso» (IG 2 dic 15:35, técnica de carrera, 925 views). No está en el sheet y no se encuentra el vídeo en el Drive (buscado por pie, paso, zancada, cadencia, técnica y en las carpetas de vídeos `1t7_U1j1pmuBa_Hd3c3dzk-FEv5FS3d5Q` y `1RGnnx-t1A1VcSP2Tt8Zj7SGyvAz1n4Ba`). No es el de «Pisar de talón» (ese ya está en TikTok desde el 15 nov). Ver pendientes.
- 3 dic 13:30 Todos empiezan en enero: publicado en TikTok.
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 4 dic 13:30 y 20:30 y todos los del 5 al 14 dic.

## Revisión 5 dic 2026 (mañana)
- No se ha programado nada: los tres reels de Instagram que faltan en TikTok no tienen vídeo en el Drive (ni en el sheet, que ya no lista los días 2 y 3 dic, ni por nombre: cinta, vergüenza, lento, técnica, pie, zancada; ni en las carpetas `1t7_U1j1pmuBa_Hd3c3dzk-FEv5FS3d5Q` y `1RGnnx-t1A1VcSP2Tt8Zj7SGyvAz1n4Ba`, donde no hay vídeos nuevos desde el 30 nov).
  - Nuevo: «¿Correr en cinta cuenta? Sí, si lo haces así» (IG 3 dic 19:05, 533 views).
  - Nuevo: «Nadie habla de esto: la vergüenza de correr lento por la calle» (IG 3 dic 16:05, 378 views).
  - Sigue: técnica «Si el pie te cae por delante del cuerpo» (IG 2 dic, 948 views).
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 5 dic 13:30 y 20:30 y todos los del 6 al 19 dic.

## Revisión 6 dic 2026 (mañana)
- No se ha programado nada: los cuatro reels de Instagram que faltan en TikTok siguen sin vídeo en el Drive.
  - Nuevo: «Zona 2, zona 4, umbral… ¿y eso qué es?» (IG 5 dic 20:55, 226 views). En el sheet está como «Entiende tus zonas sin ser experto» (sáb 5 dic, estado Idea, sin link). No hay vídeo con «zona» en el nombre ni vídeos nuevos en el Drive desde el 3 dic (solo imágenes del Calendario adviento).
  - Siguen: cinta (IG 3 dic, 568 views), vergüenza de correr lento (IG 3 dic, 399 views) y técnica del pie (IG 2 dic, 962 views).
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 6 dic 13:30 y 20:30 y todos los del 7 al 20 dic.

## Revisión 7 dic 2026 (mañana)
- No se ha programado nada: los cinco reels de Instagram que faltan en TikTok no tienen vídeo en el Drive (no hay vídeos nuevos desde el 3 dic; buscado por cuentan, 5 km, zona, cinta, vergüenza, pie, lento).
  - Nuevo: «5 km también cuentan!! No hace falta hacer 15 para que sea un entreno» (IG 6 dic 12:35, 255 views). No está en el sheet (el 6 dic lista «Más km no siempre es mejor», otro tema).
  - Siguen: zonas (IG 5 dic, 265 views), cinta (IG 3 dic, 577 views), vergüenza de correr lento (IG 3 dic, 406 views) y técnica del pie (IG 2 dic, 967 views).
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 7 dic 13:30 y 20:30 y todos los del 8 al 21 dic.

## Revisión 8 dic 2026 (mañana)
- No se ha programado nada: los siete reels de Instagram que faltan en TikTok no tienen vídeo en el Drive (no hay vídeos nuevos desde el 3 dic; buscado por lluvia, llueve, run club, luces, navidad, reto, zona, cinta, cuentan, vergüenza, pie, y en las carpetas `1t7_U1j1pmuBa_Hd3c3dzk-FEv5FS3d5Q` y `1RGnnx-t1A1VcSP2Tt8Zj7SGyvAz1n4Ba`). El sheet no lista los reels del 7 dic (lista otros temas).
  - Nuevo: «¿Llueve? Sales igual, pero así» (IG 7 dic 12:35, 1794 views). Solo están los vídeos antiguos `moncu_mono_lluvia.mp4` y `moncu_mono_lluvia_v2.mp4` (oct-nov, otro reel, el de «Día de lluvia», ya en TikTok).
  - Nuevo: «Run clubs, os retamos» (IG 7 dic 19:05, ruta navideña por calles con luces, 404 views).
  - Siguen: 5 km cuentan (IG 6 dic, 278 views), zonas (IG 5 dic, 282 views), cinta (IG 3 dic, 598 views), vergüenza de correr lento (IG 3 dic, 417 views) y técnica del pie (IG 2 dic, 975 views).
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 8 dic 13:30 y 20:30 y todos los del 9 al 22 dic.

## Revisión 9 dic 2026 (mañana)
- En Instagram no hay reels nuevos desde el 7 dic. No se ha programado nada: los siete reels que faltan en TikTok siguen sin vídeo en el Drive (lluvia 1794 views, técnica del pie 975, cinta 598, vergüenza 417, run clubs 404, zonas 282, 5 km 278). El sheet ya solo lista la semana del 8 al 13 dic, todo en estado Idea y sin links.
- Único vídeo nuevo en el Drive: `reel-presentacion-final.mp4` (8 dic, ID `10e9bKFYFnD9UaOYDMhQRqLqTYU4e5fUx`). No corresponde a ningún reel publicado en Instagram, así que no se toca hasta que salga en Instagram.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 9 dic 13:30 y 20:30 y todos los del 10 al 23 dic.

## Revisión 10 dic 2026 (mañana)
- No se ha programado nada: los once reels de Instagram que faltan en TikTok no tienen vídeo en el Drive (el único vídeo nuevo desde el 3 dic sigue siendo `reel-presentacion-final.mp4`, que no está en Instagram; buscado también por farola, 55, 10k, cena, run club, lluvia, cinta, zona, vergüenza, pie, cuentan). El sheet solo lista la semana del 9 al 13 dic, todo en Idea y sin links, y ninguno coincide con estos reels.
  - Nuevo: «El entreno de series más barato del mundo: las farolas» (IG 9 dic 15:05, 1586 views).
  - Nuevo: «¿Quieres bajar de 55 minutos en tu 10K?» (IG 9 dic 20:05, 1441 views).
  - Nuevo: «Los 4 runners que vas a ver sí o sí en la cena de Navidad» (IG 8 dic 19:05, 343 views).
  - Nuevo: «Cuando te apuntas a un run club y ya no sabes correr solo» (IG 8 dic 12:35, 258 views). No salieron en la revisión del 9 dic.
  - Siguen: lluvia (1874 views), técnica del pie (989), cinta (619), run clubs os retamos (579), vergüenza (421), zonas (299), 5 km (292).
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 10 dic 13:30 y 20:30 y todos los del 11 al 24 dic.

## Revisión 11 dic 2026 (mañana)
- No se ha programado nada: los doce reels de Instagram que faltan en TikTok no tienen vídeo en el Drive (no hay vídeos nuevos desde el 8 dic, solo `reel-presentacion-final.mp4`, que no está en Instagram; buscado también por viento, regla, contra, series, 55, navidad, cuentan). El sheet solo lista la semana del 10 al 13 dic, todo en Idea y sin links.
  - Nuevo: «La regla que nadie te cuenta para correr con viento» (IG 10 dic 15:05, 1469 views).
  - Siguen: lluvia (1880 views), farolas (1613), 10K en 55 (1483), técnica del pie (989), cinta (623), run clubs os retamos (582), vergüenza (421), cena de Navidad (362), zonas (313), 5 km (299), run club solo (263).
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 11 dic 13:30 y 20:30 y todos los del 12 al 25 dic.

## Revisión 12 dic 2026 (mañana)
- **Instagram está desconectado en Metricool.** La marca `8302615` solo tiene TikTok conectado (getBrandSettings) y las métricas de reels de Instagram vuelven vacías, así que hoy no se puede saber qué reels nuevos hay ni sacar sus copies. No se ha programado nada. Lucía tiene que reconectar Instagram en https://app.metricool.com/brands/connections?blogId=8302615.
- Drive: sin vídeos nuevos de Moncu desde el 8 dic (solo `reel-presentacion-final.mp4`, que no está en Instagram, y `gta 1 .mp4` del 11 dic, de otra cuenta y ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- Borradores sin tocar: Rodilla 26 nov 13:30, Sales a tope 27 nov 20:30, Fuerza 28 nov 13:30 y Lado 29 nov 20:30 (fechas pasadas, no se publicaron).
- Cola TikTok: vacía. Huecos libres: 12 dic 13:30 y 20:30 y todos los del 13 al 26 dic.

## Revisión 13 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). Sin reels ni copies de Instagram no se puede programar nada. No se ha programado nada.
- Drive: sin vídeos nuevos desde el 11 dic (solo `gta 1 .mp4`, ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 13 al 27 dic: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 13 dic 13:30 y 20:30 y todos los del 14 al 27 dic.

## Revisión 14 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (tercer día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). Sin reels ni copies de Instagram no se puede programar nada. No se ha programado nada.
- Drive: sin vídeos nuevos desde el 11 dic (solo `gta 1 .mp4`, ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 14 al 28 dic: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 14 dic 13:30 y 20:30 y todos los del 15 al 28 dic.

## Revisión 15 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (cuarto día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). Sin reels ni copies de Instagram no se puede programar nada. No se ha programado nada.
- Drive: sin vídeos nuevos desde el 11 dic (solo `gta 1 .mp4`, ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 15 al 29 dic: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 15 dic 13:30 y 20:30 y todos los del 16 al 29 dic.
- La herramienta add_repo no estaba disponible en esta sesión; el repo ya venía clonado con acceso de push.

## Revisión 16 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (quinto día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). Sin reels ni copies de Instagram no se puede programar nada. No se ha programado nada.
- Drive: sin vídeos nuevos desde el 11 dic (solo `gta 1 .mp4`, ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 16 al 30 dic: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 16 dic 13:30 y 20:30 y todos los del 17 al 30 dic.
- add_repo tampoco estaba disponible; el repo ya venía clonado con acceso de push.

## Revisión 17 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (sexto día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). Sin reels ni copies de Instagram no se puede programar nada. No se ha programado nada.
- Drive: sin vídeos nuevos desde el 11 dic (solo `gta 1 .mp4`, ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 17 al 31 dic: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 17 dic 13:30 y 20:30 y todos los del 18 al 31 dic.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 18 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (séptimo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). Sin reels ni copies de Instagram no se puede programar nada. No se ha programado nada.
- Drive: sin vídeos nuevos desde el 11 dic (solo `gta 1 .mp4`, ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 18 dic al 1 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 18 dic 13:30 y 20:30 y todos los del 19 dic al 1 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 19 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (octavo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). Sin reels ni copies de Instagram no se puede programar nada. No se ha programado nada.
- Drive: sin vídeos nuevos desde el 11 dic (solo `gta 1 .mp4`, ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 19 dic al 2 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 19 dic 13:30 y 20:30 y todos los del 20 dic al 2 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 20 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (noveno día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). Sin reels ni copies de Instagram no se puede programar nada. No se ha programado nada.
- Drive: sin vídeos nuevos desde el 11 dic (solo `gta 1 .mp4`, ajeno a Moncu). Los doce pendientes de abajo siguen sin vídeo.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 20 dic al 3 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 20 dic 13:30 y 20:30 y todos los del 21 dic al 3 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 21 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (décimo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías).
- Novedad en el Drive: Lucía subió el 20 dic a la carpeta Contenido (`1tQKRctPJRFngknZ95UppmK4PFLdLsTSl`) dos vídeos que parecen los pendientes de farolas y viento:
  - `no_te_falta_una_pista_farolas.mp4` (ID `1bA_10faBdf79tbUIDTqOirJfK7QI6Ag8`, 17 s, 3,2 MB): «¿No tienes pista? Usa las farolas», cierre «MÁNDASELO a quien dice que no tiene dónde hacer series».
  - `el_error_con_el_viento.mp4` (ID `1ikzuajDdYURAomtfXBqncVYVUg0bm6hK`, 16 s, 3,6 MB): «El error con el viento», cierre «GUÁRDALO para el próximo día de viento».
  - Final comprobado con ffmpeg: ninguno lleva la palabra MONCU, pero tampoco acaban con la cara del mono (logo_cara); el último fotograma es el mono de cuerpo entero corriendo con el texto de cierre.
  - **No programados**: no cumplen la regla del logo_cara al final y, sin Instagram conectado y con el sheet Semanas vacío, no hay copy de Instagram para el texto. Preguntado a Lucía.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 21 dic al 4 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 21 dic 13:30 y 20:30 y todos los del 22 dic al 4 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.

## Revisión 22 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (undécimo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: sin vídeos nuevos desde el 20 dic. Farolas y viento siguen igual que ayer (sin logo_cara al final y sin copy de Instagram), a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 22 dic al 5 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 22 dic 13:30 y 20:30 y todos los del 23 dic al 5 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer (la pregunta de farolas y viento ya se le hizo el 21 dic).

## Revisión 23 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (duodécimo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: sin vídeos nuevos desde el 20 dic. Farolas y viento siguen igual (sin logo_cara al final y sin copy de Instagram), a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 23 dic al 6 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 23 dic 13:30 y 20:30 y todos los del 24 dic al 6 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 24 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (decimotercer día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: sin vídeos nuevos de Moncu desde el 20 dic. Los únicos vídeos nuevos (23 dic, `5-ias-2027-v3.mp4` y dos versiones ANTIGUA) están en la carpeta Reels de «Instagram @luciabaezagrowth», la cuenta personal de Lucía, y no son de Moncu: no se tocan. Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 24 dic al 7 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 24 dic 13:30 y 20:30 y todos los del 25 dic al 7 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 25 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (decimocuarto día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: sin vídeos nuevos de Moncu desde el 20 dic (solo los de `5-ias-2027` del 23 dic, de la cuenta personal de Lucía, que no se tocan). Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 25 dic al 8 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 25 dic 13:30 y 20:30 y todos los del 26 dic al 8 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 26 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (decimoquinto día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: sin vídeos nuevos desde el 24 dic. Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 26 dic al 9 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 26 dic 13:30 y 20:30 y todos los del 27 dic al 9 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 27 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (decimosexto día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: único vídeo nuevo `NO PUBLICAR · voz mala · portada-en-miniatura.mp4` (27 dic, ID `157WRMbGJtza9_V_ngtf7rfwJzasez-2h`). Marcado por Lucía como no publicable: no se toca. Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 27 dic al 10 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 27 dic 13:30 y 20:30 y todos los del 28 dic al 10 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 28 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (decimoséptimo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: sin vídeos nuevos desde el 27 dic (solo `NO PUBLICAR · voz mala · portada-en-miniatura.mp4`, que no se toca). Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 28 dic al 11 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 28 dic 13:30 y 20:30 y todos los del 29 dic al 11 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 29 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (decimoctavo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: sin vídeos nuevos desde el 27 dic (solo `NO PUBLICAR · voz mala · portada-en-miniatura.mp4`, que no se toca). Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 29 dic al 12 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 29 dic 13:30 y 20:30 y todos los del 30 dic al 12 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 30 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (decimonoveno día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: sin vídeos nuevos desde el 28 dic. Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 30 dic al 13 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 30 dic 13:30 y 20:30 y todos los del 31 dic al 13 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 31 dic 2026 (mañana)
- **Instagram sigue desconectado en Metricool** (vigésimo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: único vídeo nuevo `Reel 350 ideas (texto en pantalla).mp4` (30 dic, ID `1Q92cFXZmhkGO1_xJTTmBoB8O6Gw-7wHr`), en la carpeta Reels de «Instagram @luciabaezagrowth», la cuenta personal de Lucía: no es de Moncu, no se toca. Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 31 dic al 14 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 31 dic 13:30 y 20:30 y todos los del 1 al 14 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 1 ene 2027 (mañana)
- **Instagram sigue desconectado en Metricool** (vigesimoprimer día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: único vídeo nuevo `portada-en-miniatura-v2.mp4` (1 ene, ID `1NgLbx3T6HLyHbj9Al2uC1JRFqHnyiRBb`), en la misma carpeta que «Reel 350 ideas» (cuenta personal de Lucía, `1towUqXsMYFkASlbOot2UYBjW0mWQ5D1o`): no es de Moncu, no se toca. Farolas y viento siguen a la espera de la respuesta de Lucía. El sheet Semanas sigue vacío.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 1 al 15 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 1 ene 13:30 y 20:30 y todos los del 2 al 15 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada nuevo respecto a ayer.

## Revisión 2 ene 2027 (mañana)
- **Instagram sigue desconectado en Metricool** (vigesimosegundo día: getBrandSettings solo muestra TikTok y las métricas de reels de Instagram vuelven vacías). No se ha programado nada.
- Drive: nueva carpeta «Campaña parte social Moncu (enero 2027)» (ID `1Y1JQn6H2kuhj968GylofHdjXMR0gaFnj`, dentro de `1t7_U1j1pmuBa_Hd3c3dzk-FEv5FS3d5Q`), creada el 1 ene con seis vídeos: `01_teaser_social.mp4`, `02_lanzamiento_social.mp4`, `03_campana_no_se_puede_mentir.mp4`, `04_campana_amigo_que_miente.mp4`, `05_campana_crush_run_club.mp4` y `06_campana_reto_semanal.mp4`. Sin Instagram conectado no se puede saber si ya salieron como reels ni sacar su copy, y es una campaña de lanzamiento: no se tocan hasta que se vean publicados en Instagram (y, si llevan fecha, preguntar a Lucía antes).
- Otros vídeos nuevos del 1 ene (`metricool-hook-1` y `Reel 350 ideas (con Lucía)`, varias versiones) están en la carpeta de la cuenta personal de Lucía (`1towUqXsMYFkASlbOot2UYBjW0mWQ5D1o`): no son de Moncu, no se tocan. Farolas y viento siguen a la espera de la respuesta de Lucía.
- En TikTok no se ha publicado nada desde el 3 dic (Todos empiezan en enero).
- getScheduledPosts del 2 al 16 ene: vacío (ni programados ni borradores en ese rango).
- Cola TikTok: vacía. Huecos libres: 2 ene 13:30 y 20:30 y todos los del 3 al 16 ene.
- add_repo no estaba disponible; el repo ya venía clonado con acceso de push.
- Sin aviso a Lucía: no hay nada programado ni ningún fallo nuevo; la campaña de enero no se puede cruzar con Instagram mientras siga desconectado.

## Pendientes
- Reconectar Instagram en Metricool (desconectado el 12 dic o antes, sigue así el 2 ene). Cuando vuelva, cruzar los vídeos de la campaña de enero (carpeta `1Y1JQn6H2kuhj968GylofHdjXMR0gaFnj`) con los reels publicados. Sin eso la revisión diaria no ve los reels nuevos.
- Farolas y viento: vídeos ya en el Drive (ver revisión 21 dic), pero acaban con el mono corriendo, no con la cara del mono, y falta el copy de Instagram. Lucía tiene que decir si valen así (o pasar versión con logo_cara) y darnos el copy o reconectar Instagram.
- Viento «La regla que nadie te cuenta para correr con viento» (IG 10 dic, 1469 views): ver línea anterior.
- Farolas «El entreno de series más barato del mundo» (IG 9 dic, 1586 views): ver línea anterior. 10K «¿Quieres bajar de 55 minutos en tu 10K?» (IG 9 dic, 1441 views), cena de Navidad «Los 4 runners que vas a ver» (IG 8 dic, 343 views) y run club «Cuando te apuntas a un run club» (IG 8 dic, 258 views): vídeos no encontrados en el Drive. Pedir a Lucía que los suba al Drive (o diga dónde están) para programarlos.
- Lluvia «¿Llueve? Sales igual, pero así» (IG 7 dic, 1794 views): vídeo no encontrado en el Drive. Pedir a Lucía que lo suba al Drive (o diga dónde está) para programarlo.
- Run clubs «Run clubs, os retamos» (IG 7 dic, 404 views): vídeo no encontrado en el Drive. Reto navideño, sin fecha fija; pedir a Lucía el vídeo.
- 5 km «5 km también cuentan!!» (IG 6 dic, 255 views): vídeo no encontrado en el Drive. Pedir a Lucía que lo suba al Drive (o diga dónde está) para programarlo.
- Zonas «Zona 2, zona 4, umbral… ¿y eso qué es?» (IG 5 dic, 226 views): vídeo no encontrado en el Drive. Pedir a Lucía que lo suba al Drive (o diga dónde está) para programarlo.
- Cinta «¿Correr en cinta cuenta?» (IG 3 dic, 533 views) y vergüenza «Nadie habla de esto: la vergüenza de correr lento» (IG 3 dic, 378 views): vídeos no encontrados en el Drive. Pedir a Lucía que los suba al Drive (o diga dónde están) para programarlos.
- Técnica «Si el pie te cae por delante del cuerpo, frenas en cada paso» (IG 2 dic, 925 views): vídeo no encontrado en el Drive. Pedir a Lucía que lo suba al Drive (o diga dónde está) para programarlo.
- Cyber Monday «Se acabó el Black Friday y las marcas vuelven a sus precios» (IG 1 dic, 280 views): promo con fecha y vídeo no encontrado en el Drive. Preguntar a Lucía si lo quiere en TikTok y dónde está el vídeo.
- Black Friday «¿Cuántos Moncus necesitas…? Cero» (IG 24 nov, 733 views, y 25 nov, 430 views; vídeos en el Drive: `Reel 1 · Tragaperras Black Friday.mp4` ID `1yKphVCtXwV7u_T3i1kK9QwMz3EQKqz-v` y `Reel 2 · Ticket Black Friday.mp4` ID `1-9ZNckrGk12Xgl9oxg4AFWERbW0dwHu0`). Campaña con fecha (hasta el 29 nov) y los huecos de 13:30 y 20:30 están llenos hasta el 30. No programado: preguntar a Lucía si los quiere en TikTok (en otro horario antes del 29 o en lugar de algún borrador).
- «Comenta garmin y participa!» (IG 24 nov, 173 views): sorteo, preguntar a Lucía.
- Tres reels del 24 nov en Instagram que no están en el sheet ni en el Drive: «Comenta GARMIN y gana miles de premios» (1 view), «Comenta CORRER y gana miles de premios GRATIS!» (16 views) y «Comenta CORRER, la app que te premia por correr» (149 views). Hablan de premios, sorteos, «gratis» y «puntos». Preguntar a Lucía si se suben a TikTok y dónde está el vídeo.
- 47 insignias (14 nov, 2875 views IG): no está en el Drive con ese nombre. El único vídeo parecido es `moncu_medallas_v2.mp4` (ID `10Ie_PkdU6xs89Wvf1pk-bZruNdb8FmDa`, 17 s, «Tu app te da una medalla», acaba con la cara del mono), pero no es seguro que sea el mismo y lleva «GRATIS» y la zapatilla Adidas. Preguntar a Lucía antes de subirlo.
- Reel del 29 sep («Quién te diga que correr no te da productos gratis», 688 views IG): no está en TikTok ni se encuentra en el Drive. Además dice «gratis» y lleva 11 hashtags con marcas. Preguntar a Lucía si se sube.
- Behobia (9 nov): evento pasado, preguntar a Lucía antes (archivo 1DFpU-NAbTGqSUKIVSTuJfZqblpe5tXWj).
