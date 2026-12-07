# Reglas de Lucía (prevalecen sobre estilo.md si chocan)

## Marca
- Se escribe "Moncu" (con C). La moneda se llama "Moncus", nunca "puntos".
- Logo = cara del mono con gorra (`assets/brand/logo_cara.png`). Nunca la palabra "MONCU" en una caja blanca como logo. Moncus siempre con la moneda oficial (`moneda_moncu.png`). Premios con las imágenes reales de producto (`prod_*.png`).
- **El morado manda.** Santi quiere menos amarillo: el lima #E5F38B solo como toque puntual (una palabra o un detalle, por ejemplo las medallas de una portada). Nunca varios elementos lima.
- Premium siempre en dorado #E8B84A.
- Profesional y sobrio, nada infantil ni con muchos colores.

## Mono
- No dibujar cuerpos ni poses nuevas a mano: queda "cutre". Usar los fotogramas oficiales (`assets/mono/m00-m46.png`, ciclo `floor(t*24)%47`) y las poses de `assets/poses/`. Retoques pequeños sobre fotogramas oficiales (cara de preocupación, bocadillo de pensamiento) sí.
- Variar el plano: zoom, congelado, plano corto. No siempre corriendo de lado.

## Guiones (voz ElevenLabs, Roger – Calm, Clear and Neutral)

- Hooks: elegir siempre de docs/hooks.md (banco de 100 hooks de Lucía) y apuntar el usado.
- Hook potente en los 3 primeros segundos; el runner tiene que sentirse identificado y llevarse valor.
- Moncu solo entra como último punto de la lista (ver plantilla). Siempre habla como Moncu ("En Moncu nos dimos cuenta…"), nunca "hay apps como Moncu".
- Variar estructura (no siempre "3 consejos: 1, 2, 3") y tono. No empezar con "tranquilo". No abusar de "compi".
- Voz humana, rápida, con coletillas. Nunca "morir" (usar "sufrir").
- Con energía y ritmo: los guiones planos se rechazan.
- **Acento castellano de España, nunca latino** (Lucía, 23 nov: "Baja de 25" salió con acento latino y hay que rehacerlo). Al pedir la voz, elegir en ElevenLabs una voz con acento de España y comprobarlo antes de montar.
- **Más corto y con más ritmo** (Lucía, 23 nov, sobre "Baja de 25": unos 15 s, no 30). Ritmo en todo: en lo que se dice, en cómo se dice y en el montaje. Guion de ~40 palabras para 15 s.

## Plantilla obligatoria de reel (18 nov 2026, datos de retención de Instagram)
Los reels pierden el 40-46 % en los 3 primeros segundos si arrancan con una pantalla de texto quieta, y la gente se va hacia el segundo 12-20. "6 trucos para ahorrar" es el único con meseta (~45 % hasta el final de la lista) y "47 insignias" (16 s, acaba en la app) es el que más convierte.
1. **Duración 20-30 s, nunca más de 30** (guion de ~70 palabras como máximo). Si una idea necesita más, no es un reel: avisa a Lucía para hacerla carrusel.
2. **Segundo 0-1: el mono corriendo con la promesa encima**, con un número y un beneficio concretos ("6 trucos para ahorrar"). Nunca una pantalla de texto quieta. Promesa amplia, que enganche a cualquier runner, no solo a quien tiene el problema.
3. **Segundo 1-25: lista rápida, ~3 s por punto**, con "Truco 1", "Truco 2"... en pantalla y un antes y un después visual cuando se pueda.
4. **El último punto de la lista es Moncu, dentro de la lista y nunca después** ("y el último: que te paguen por correr"). Luego solo 1-2 s de cierre con el logo real y "link en la bio".
5. El humor con el que el runner se identifica es lo que más se comparte: úsalo en el gancho y en los puntos.
Esta plantilla prevalece sobre "pilares 1, 2 y 4 no venden": ahora todos los reels rematan con Moncu como último punto.

## Vídeo
- Música muy baja, nunca protagonista.
- No acelerar vídeos enteros de forma uniforme (se nota). Si hay que dar ritmo, se retoca por bloques.
- Sincronía exacta: cada tarjeta/texto entra cuando la voz lo dice.
- Logo real al final (cara con gorra), con "LINK EN LA BIO" cuando el vídeo es de Pilar 3.
- **El logo del cierre (cuando invitamos a descargar la app) es SIEMPRE la cara del mono (`logo_cara.png` o `icon.png`), nunca un cuadrado con la palabra "MONCU".** Lucía, 23 nov: ya se había pedido muchas veces. Revisar el último fotograma de cada vídeo que se toque, también los de Santi (p. ej. "Medallas que no te puedes poner" llevaba la palabra; corregido en moncu_medallas_v2).

## Portadas
- **Variar el estilo de cada portada** (Lucía, 19 nov): no repetir siempre la plantilla "icono + pill morada + titular + firma". Alternar conceptos visuales (pase VIP con sello, gráfica, objeto protagonista, textura de fondo, composición en diagonal...) manteniendo colores de marca y zona segura del grid.
- Gancho que genere ganas de entrar; se entiende en un segundo. Nada tachado ni confuso.
- Todo centrado entre y≈440 y y≈1480 para sobrevivir al recorte del grid (3:4 y 1:1). Comprobar siempre con `_grids.png`.
- Pill morada con la pregunta/contexto + titular enorme en Anton blanco con una parte en #B6A4FF o lima puntual. Firma pequeña logo + MONCU.
- Sin coletillas tipo "Spoiler…" debajo del titular salvo que se pida.
- La portada va como primer frame del vídeo.
- **La portada NO replica el vídeo** (Lucía, 22 nov): concepto, fondo y recurso distintos a los del vídeo (p. ej. vídeo oscuro con cronómetro → portada morado vivo con el mono y un bocadillo). Titular clarísimo y directo, lo primero que se lee.
- Portadas de reel: morado vivo o fondos de marca, texto centrado y un toque divertido (bocadillo, líneas de velocidad, sticker). El fondo lavanda claro es solo para carruseles.
- En el sheet, la celda Portada lleva solo el texto **lista** con el link a la imagen; nunca la descripción.

## Carruseles y stories (Lucía, 22 nov 2026)
- **El mensaje principal es el título, enorme.** Si la pieza va de Black Friday, "BLACK FRIDAY" ocupa media pantalla; nunca en una etiqueta pequeña.
- **Fuera las etiquetas/píldoras pequeñas** ("QUÉ ES", "TIPO 1 DE 6", "BLACK FRIDAY · MONCU"...). Solo si hacen falta de verdad. El "DESLIZA" de la primera slide sí.
- **Menos texto, más imagen.** Producto real (zapatillas, geles, ropa, reloj...) con `assets/brand/prod_*.png`; ilustraciones del mono. Nunca inventar productos ni usar fotos que no sean nuestras.
- **3 slides por defecto** (gancho · contenido · CTA). Más solo si el formato lo pide (listas tipo "tipos de runner").
- Claro, directo, grande y llamativo. Variar el fondo: morado vivo (#7B5CF0 → #5B3FD0) para lo promocional, negro para lo informativo. Nada de todo negro con texto pequeño: queda monótono.
- Tono cercano y directo, hablándole al runner en segunda persona e imperativo: "Baja de 25 min en tu 5K", no "Bajar de 25 min en 5K". Nada de infinitivos ni frases generalistas en títulos, hooks y copies.
- Tono cercano, hablando al runner ("Oye, que esta semana...").
- **Una story = un mensaje.** Si en el calendario una story junta dos cosas (Black Friday + sorteo), se hacen dos stories y se separa la fila en el sheet.
- Referencia aprobada: story del sorteo Trofeo Akiles (morado vivo, titular enorme con caja negra, número gigante).

## Copy
- Breve, SEO (palabras que busca el runner en la primera línea), cierre con pregunta o "Guárdalo".
- **Nunca repetir el texto de la portada**: el copy la complementa.
- **Máximo 5 hashtags** (límite de Instagram desde dic 2025; con más no se publica o se recortan). Específicos del tema antes que genéricos: 1 de nicho del tema, 1-2 de comunidad runner en España, 1 de formato o intención y #moncu. Nunca de relleno (#reels, #explore, #instagood).
- SEO: la palabra que busca el runner va en la primera línea del copy (Instagram indexa el texto, no solo los hashtags).
- Nada de dos puntos en prosa ni frases que suenen a IA.

## Tienda nueva + Black Friday (Lucía, 23 nov 2026)
- La tienda nueva (categorías Nutrición, Salud, Ropa, Zapatillas, Accesorios) y el Black Friday van juntos en un solo mensaje: "abrimos tienda nueva y, por Black Friday, todos los descuentos a 0 Moncus". No separar en piezas que hablan solo de una cosa.
- Nunca llamar a Moncu "marketplace" en el contenido.
- Se pueden usar capturas reales de la app (grabación de Lucía) en vídeos y carruseles.
- **Black Friday es toda la semana**, no solo el viernes. Decirlo siempre ("Black Friday toda la semana", "hasta el domingo 29") para que no parezca que la tienda o los descuentos llegan el viernes.
- **"0 Moncus" tiene que destacar**: es el gancho. Grande, en su propio bloque (tarjeta blanca o número gigante), nunca como una línea más.

## Escritura (Lucía, 23 nov 2026)
- **Nada de "·" entre palabras** (ni en slides, ni en copies, ni en notas): queda a IA. Usar comas, saltos de línea o frases normales.

## Mono en acción (Lucía, 23 nov 2026)
- Si el mono tiene que hacer algo (abrir una persiana, arreglar, señalar), usar la ilustración que encaje (`mantenimiento.webp` para abrir o arreglar, `mapa.webp` recortado para señalar) y animarla con saltos, squash y giros. No el ciclo de correr si no está corriendo.

## Proceso (Lucía, 22 nov 2026)
- **Todo de una vez, sin pedir permiso entre pasos.** Guion → voz en ElevenLabs → montaje → portada → subida al Drive → sheet. Lucía no tiene que pedir cada paso; si un paso se bloquea, se dice en el resumen qué falta exactamente y se deja todo lo demás listo.
- Voz: generarla por la API de ElevenLabs (necesita `api.elevenlabs.io` permitido y la API key). Desde el Chrome de Lucía se puede generar, pero el mp3 se queda en su ordenador: no sirve para la tarea nocturna.

## Voz (Lucía, 23 nov 2026)
- **Voz por defecto desde el 28 nov: Roger – Calm, Clear and Neutral** (la eligió Lucía porque Mark Dou salía latino con Eleven v4). Antes (histórico): Mark Dou – Global Modern Narrator (Lucía, 24 nov: le gusta, no quiere voz de señor mayor; nada de Martin Osborne). Tiene que sonar de España: solo salió latina en el vídeo «Baja de 25». Antes de montar, escuchar el audio; si suena latino, regenerar (mismo modelo y ajustes que los audios buenos de Mark Dou, idioma español de España si la interfaz lo permite).
- **Reels cortos: 15-20 s.** Guion de ~40-50 palabras. 3-4 puntos muy breves, sin relleno.
- Nunca el punto medio "·" entre palabras en textos, copies ni piezas: parece escrito por IA.

## Hashtags y sheet (Lucía, 23 nov 2026)
- **Hashtags: siempre con el banco de `docs/seo-redes.md`** (datos reales de Instagram). Nada de inventarlos. 5 máximo: tema + comunidad en español + comunidad España + formato + #moncu.
- **Publicado en el sheet:** cuando Lucía avise de que algo está subido, se marca la fila entera (A-G) con fondo gris #D9D9D9 (el 4.º gris empezando por el blanco). No tocar ese color en otras filas.

## Black Friday y tienda: 0 Moncus NO es gratis (24 nov)
- En Moncu cada producto tiene un descuento que se canjea gastando Moncus. «0 Moncus» = ese descuento se aplica sin gastar Moncus. Nunca decir ni dar a entender que algo es gratis («todo a 0», «TOTAL 0», «PAGADO CON 0»). Fórmula: «descuentos a 0 Moncus».
- Enseñar producto real con su precio, el descuento y los Moncus tachados a 0 (estilo `work/_comun/producto.css`, ejemplo `work/tienda_v2/cards.py`).
- Productos: usar los recortes de `assets/productos/` (capturas de la tienda del 24 nov, fondo limpio). No usar las zapatillas Adidas (`prod_shoe`); de calzado/ropa solo Blue Banana. Si un producto no se recorta bien, pedir a Lucía una captura mejor.
- No llamar «marketplace» a Moncu en el contenido.

## CTA de cierre en reels y carruseles (24 nov)
- Todos los reels y carruseles acaban con el bloque lima «COMENTA [MONCU] / y te mandamos el link para descargarte la app 📲» (clase `.cta` en `work/_comun/base.css`; en reels va en la tarjeta final, con la cara del mono debajo). Sustituye a «Link en la bio».
- En el copy, la línea «Comenta MONCU y te mandamos el link para descargarte la app 📲» va justo antes de los hashtags.

## Portadas de reel y cuadrícula (24 nov)
- La cuadrícula del perfil recorta la portada a 3:4 por el centro (y 240 a 1680 en 1080x1920). Todo el texto y lo importante tiene que caber ahí; comprobar con el recorte antes de subir.
- Fondo negro con rayos para la campaña Black Friday: le gusta.

## Hashtags (24 nov, sustituye a lo anterior)
- Fórmula: 1 de tema + #running #runners #correr #runningespaña (ver docs/seo-redes.md). Nada de #corredores, #correresvida, #carreraspopulares ni tags de frase.
- Palabra clave en la primera frase del copy.

## Reels: ritmo, repetición y CTA (25 nov)
- Máximo 20 s. Muy al grano: gancho, claves y cierre, sin relleno.
- Voz más rápida pero no excitada ni gritona (si hace falta, atempo ~1.1 y pausas cortas).
- No repetir consejos ya usados en otros vídeos (p. ej. «si no puedes hablar, vas rápido» está quemado). Antes de escribir un guion, revisar los guiones y copies anteriores.
- «Comenta MONCU» NO va en todas las piezas: no seguidas ni en todo. Variar el CTA según la pieza: «Guárdalo y mándaselo a tus colegas del run club», guardar, etiquetar, pregunta...
- Si hace falta, crear músicas nuevas para no repetir siempre la misma base.

## No perder lo que ya funciona (25 nov)
- Al aplicar un cambio nuevo, no quitar ni sustituir elementos que ya estaban y le gustaban, salvo que Lucía lo pida expresamente.
- Cierre de reels para guardar: la cara del mono y debajo «GUÁRDALO» en letra blanca grande (el estilo de siempre). No usar la caja lima de «Comenta MONCU» para guardar.
- No meter la coletilla de Moncus al final de los consejos («cada kilómetro suave también suma Moncus»). El cierre es «Guárdalo» y ya está.

## Estructura de los reels que funcionan (26 nov)
Ganadores: «Baja de 25 min en tu 5K» (work/bajar25_5k), «Correr es gratis… ¿eh?» (ejemplos/v06), «¿Quieres correr más rápido? Corre más lento» (ejemplos/v05).
Fracasos: «Gemelos cargados» y la tragaperras de Black Friday (consejos genéricos o promo sin valor).
- Gancho en 0-2 s con un problema concreto y reconocible (no una frase genérica).
- Un contador en pantalla que cambia con cada clave (cronómetro, € gastados, km, temperatura...).
- 3-4 claves cortas, cada una con un dato concreto (número, ritmo, km, grados).
- Ritmo rápido, máximo 20 s, cierre «GUÁRDALO».
- Temas nuevos cada vez: no repetir consejos ni fondos de los vídeos anteriores.

## Colores (26 nov)
- Protagonistas: MORADO o NEGRO. Nada de azul.
- El lima/amarillo (#E5F38B) solo para detalles (una palabra, un número pequeño, un subrayado), nunca de fondo ni como bloque principal.
- Variar entre portadas jugando con morado y negro (degradados, cajas blancas o moradas), no con colores nuevos.

## Nada médico (27 nov)
- No recomendar cosas médicas ni de fisio (lesiones, dolores, tratamientos): no somos profesionales sanitarios. Contenido de runner: entrenamiento, material, ropa, carreras, motivación, comunidad, seguridad.
- El reel de la nieve («¿Qué te pones con 4 grados?») funcionó muy bien: añadirlo a los de referencia (ambiente visual claro del tema + contador + claves con dato).

## Acento de la voz (27 nov)
- Mark Dou es una voz americana multilingüe: según la generación puede salir con acento latino. Lucía lo ha detectado otra vez (reel «¿Siempre llegas el último?»). El acento tiene que ser SIEMPRE castellano de España.
- Propuesta pendiente de que Lucía elija: pasar a una voz nativa de España y joven (p. ej. «Marc - Calm & Youthful», Spanish Peninsular, en la biblioteca de ElevenLabs).
- Claude no puede escuchar los audios: antes de montar, pedir a Lucía que confirme el acento o usar una voz nativa peninsular.

- 28 nov: Mark Dou con el modelo Eleven v4 salía latino incluso con el idioma forzado a Español (España). No volver a gastar créditos probando voces sin que Lucía lo pida. Voz: Roger.

## Antes de gastar créditos (28 nov)
- ANTES de proponer un reel, revisar el Instagram @moncu_es (perfil → leer los captions de todos los posts) para no repetir tema. Ya hechos (28 nov): Black Friday tienda, 5K en 25 min, cuánto te gastas corriendo, zapas de carbono, empezar demasiado fuerte / km 3, «¿sales o mañana?», correr es gratis, motivación dura 3 días, rodilla km 8, corre más lento, pisar de talón, ¿fallaste ayer?, estirar antes, recuperar tras carrera, día de lluvia, productos gratis, frío 4°, zapas 820 km, correr de noche.
- Proponer a Lucía la idea (hook + 3 claves + CTA) y ESPERAR su OK antes de generar la voz en ElevenLabs.

## Variedad en el perfil (29 nov)
- No copiar-pegar: misma lógica (hook, pocos segundos, claro) pero cambiar en cada reel la escena, la colocación de los elementos, el tipo de contador y la portada. Que el grid no parezca un copia-pega.
- Fondos rotando: blanco (el blanquito ya usado), negro, morado oscuro y morado. Nunca el mismo morado siempre.
- Amarillo/lima solo como detalle: nunca fondo ni elemento grande.
- Ideas que Lucía quiere grabar ella (vídeos humanos): «Dime que eres runner sin decirme que eres runner». No hacerlos en IA.
- «Entiende tus zonas» tiene potencial de serie: proponer más de uno.

## Planificador de Pacer Studio (30 nov)
- Las piezas terminadas se suben al Planificador de Pacer Studio (pacer-studio.vercel.app, Supabase `content_items`, cuenta moncu_es = 17841404017220786) con copy, hashtags (columna aparte), hora y archivos (vídeo MP4, fotos en JPEG; carrusel 2-10). Archivos: se suben desde la propia app (input de archivos de la pieza).
- NUNCA marcar «Publicar automáticamente» ni programar: `publicar_auto=false`, `estado_pub=null`. Programa Lucía.
- Ritmo: 2 publicaciones al día + stories todos los días.

## Audio: NUNCA cortar palabras (30 nov, error repetido dos veces)
- No recortar la voz por tramos detectados (se comía finales de palabra). Usar `tools/proc2.py`: solo acorta silencios largos (>0,22 s, umbral muy bajo) y comprueba que la energía de la voz se conserva al 100 %. Si la comprobación no da ~1,00, no se sube.

## Carruseles ilustrados (1 dic)
- Lucía: los carruseles solo de color plano + texto son «un muermo». Usar escenas ilustradas con el mono (assets/mono, assets/poses/ilustraciones), casitas, pájaros, sol/luna, objetos dibujados, como los reels del principio.

## Story interactiva con cada pieza (2 dic)
- Cada vez que Lucía pida un reel, carrusel o post, entregar también una story interactiva que lo acompañe (encuesta, quiz, caja de preguntas o slider) con hueco libre para el sticker. Objetivo: comunidad.
- Banco inicial: work/stories_s49 (14 stories: Adviento, Garmin, Navidad, frío, comunidad).

## Guiones con frases completas (2 dic)
- Escribe los guiones con frases naturales en castellano, como hablaría una persona: «Prueba a hacer un día muy suave y otro con cambios de ritmo».
- Evita las enumeraciones de palabras sueltas («Rodajes suaves. Zapatillas. Constancia.»): suenan robóticas.
- Mantén el ritmo rápido, pero si un reel necesita alargarse un poco para que se entienda mejor, se alarga.

## Imágenes de producto y elementos (5 dic)
- Evita recortar imágenes de baja calidad o con fondo (se nota el cuadrado y queda cutre). Si falta un elemento limpio (PNG con fondo transparente, logo en buena calidad), pídeselo a Lucía antes de montar.
- Los productos van con fondo transparente, sin recuadro ni marco.
- En las stories del Adviento solo van: premio de hoy, plantilla y ganador (sin teaser de «premio sorpresa»).
- Sin aro de halo más claro alrededor del círculo del premio.

## Calidad de los reels (6 dic)
- Evita emoticonos en vídeos, stories y diseños: dibuja los elementos.
- Evita el recurso de «icono dentro de un círculo» y las plantillas genéricas repetidas: cada reel con su escena propia, variada, con color y muchos elementos (como los primeros: casitas, pajaritos, ciudad, personajes).
- Poco texto en pantalla: frases cortas y grandes.
- Fondos con profundidad (capas, luces, degradados), no planos.
- Mejor pocos vídeos y buenos: si son muchos, ir por tandas y avisar a Lucía.

## Horas y formato de publicación automática (7 dic)
- Reels de la semana del 9 al 13 de diciembre programados a las 16:00 y a las 21:00. En los últimos 90 días, los reels de la tarde-noche llegaron a más gente que los de las 13:30 (hay pocos datos por hora, así que hay que revisarlo cada mes).
- Los carruseles se diseñan en 1080x1440, pero la API de Instagram solo publica imágenes entre 4:5 y 1,91:1. En Pacer se sube una copia recortada a 1080x1350 (se quitan 45 px arriba y abajo, que caen en el margen de seguridad). Si se publica a mano desde la app, se usa la versión 3:4.

## Carruseles (7 dic)
- No poner contador de páginas («3/10») en las imágenes del carrusel.
- En el adviento, el mono del día 9 (Faster Wear) es el diseño del 5 de diciembre con la braga dibujada (premio_d09.png). Evita los montajes del mono con la foto de la braga.
