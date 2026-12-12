# Sistema de diseño v4 «Sobria» · La Cima del Alma

David pidió (12/12, sobre la v3): menos colores mezclados, algo sobrio y high end; botones que llevan a
otras partes de la página más elaborados y claros; más fotos recientes; en el inicio, más validación.
La v4: hueso, tinta y UN solo verde azulado de la marca; franjas oscuras (noche) para contraste;
las fotos ponen el color. Los pasteles de la Identidad 2.0 viven solo dentro de la estrella del logo.

## Color (variables en src/estilo.css)
| Nombre | Hex | Uso |
|---|---|---|
| papel (hueso) | #F5F2EC | fondo general |
| claro | #FBFAF7 | láminas claras y tarjetas |
| piedra | #EBE7DF | lámina alterna (clase f-menta) |
| noche | #262B2B | franjas oscuras (clase f-durazno), cierre y pie |
| tinta | #1E2A2C | texto |
| acento | #22696E | botones, enlaces, números; el único color |

Las clases de la v3 siguen funcionando pero ahora son neutras: `f-papel` hueso, `f-claro` claro,
`f-menta` piedra, `f-salvia` gris verdoso muy claro, `f-amarillo` hueso cálido, `f-durazno` y `f-grafito` noche.
Prohibido: morado, rosa, durazno, amarillo o menta como fondos; degradados; sombras de tarjeta.

## Botones
- Principal `.boton` (WhatsApp lo arma build.py): pastilla verde azulada con el ícono en un círculo a la derecha.
- Secundario `.enlace-flecha`: pastilla de borde fino con flecha en círculo. Si el href empieza con `#`, la flecha apunta hacia abajo (lleva a otra parte de la misma página). Úsalo para «Así trabajo», «Ver en YouTube», etc.
- Índice de caminos: `<ul class="indice">` con `fila_indice(clave, foto, titulo, texto, posicion)` de base.py; `.destacado` para un camino principal con foto grande.

## Letra
- Títulos: Bodoni Moda, óptica 16 (h1, h2, h3). Grandes. Sin palabras resaltadas en cursiva o en otro color.
- Texto: Source Sans 3. Bajadas (`.lead`) en cursiva, como dice el kit de marca.
- `.antetitulo`: cursiva, en minúscula normal. Úsalo poco: solo donde aclare. Nunca MAYÚSCULAS.

## Clases disponibles (no inventes otras si una de estas sirve)
Láminas (en `<section class="...">`): `f-papel` (por defecto), `f-claro`, `f-menta`, `f-salvia`,
`f-durazno`, `f-amarillo`, `f-grafito`, `f-hojas` (papel con textura de hojas). Alterna colores
para que cada lámina se distinga de la siguiente; no pongas dos del mismo color seguidas.


Piezas (funciones en base.py; `from base import *`):
- `portada(ante, titulo, lead, foto, alt, clase, acciones, posicion)`: clase "" (menta), "salvia", "durazno", "papel". Sin foto → papel con hojas.
- `cierre(titulo, texto, foto, alt, boton="{{WA}}")`: foto + lámina durazno con el botón de WhatsApp. Úsala al final de cada página en vez del viejo bloque `degradado`.
- `foto_ancha(foto, alt, posicion)`: foto a sangre entre láminas (fuera de `<section>`).
- `testimonios(lista, idioma, cuantos, desde)`: tarjetas con foto, deslizables en celular.
- `logos()`: los 14 logos en celdas iguales. `cifras(idioma)`, `cuerpos(idioma)`, `camino(idioma)`.
- `servicio(...)`: va dentro de `<div class="servicios deslizar">`.
HTML con clases: `.cabeza` (div con h2 + p.lead; en escritorio quedan lado a lado; `.cabeza.sola` para solo h2),
`.dos-col` (+`.arriba`), `.foto-marco` (arco), `.foto-redonda`, `.mosaico` (2-4 fotos: la primera grande),
`.deslizar` (fila táctil en celular, rejilla en escritorio; `style="--cols:2"` si quieres 2 columnas),
`.pista` (p bajo un .deslizar: «Desliza para ver más»), `.frases`, `.cita-grande`, `.pasos` (solo si es
secuencia real; `.cuatro` para 4), `.lista-check`, `.rejilla` + `.r2`/`.r3`/`.r4`, `.tarjeta` (con `style="--c:var(--menta)"`),
`.precio` + `.valor`, `.aviso`, `.audio`, `.plataformas`, `.episodio-portada`, `.boton` (+`.claro`, `.blanco`, `.chico`),
`.enlace-flecha`, `.acciones`, `.estrecho`, `.centro`, `.nota`.
Si de verdad necesitas una pieza nueva, escribe su CSS en `src/extra/<tu-pagina>.css` (mobile-first,
con las variables de color) y nunca toques `src/estilo.css` ni `base.py`.

## Fotos disponibles (src/img, usa la .webp)
Nuevas (12/12): machu-picchu (David sonriendo, Machu Picchu de fondo, horizontal), sacsayhuaman (David de pie
frente al muro inca, vertical), sacsayhuaman-cuadrada, muro-inca (selfie frente al muro, horizontal),
cascada (selfie en una cascada, vertical), montana (David y un amigo en una cima, horizontal), ruinas (ruinas y cielo),
retrato (retrato de estudio riendo; NO recortar la cabeza: usa `<figure class="retrato">`), grupo-peru (6 hombres en
Perú, cuadrada: grupo), boda-oficia (David oficiando una boda en la playa, vertical; SÍ se puede usar), velas,
suculenta-cuarzo (matera con suculentas y cuarzo, interior), suculenta-jardin (lo mismo en jardín), medallon.
Anteriores: david-cuenco, david-orquideas, david-sonrisa, manos-cuenco, cristales, cristal, ep2-obsesiones,
sello, estrella-color, simbolo-teal, logo-completo, hojas. Testimonios en img/t/.
Nunca fotos del matrimonio propio de David (las bodas que oficia sí).

## Texto
- Menos texto: corta cerca de un tercio. Frases cortas. Una idea por lámina.
- Tono: lee /mnt/project-files/Guia de tono de voz (borrador).md. Se escribe de «tú», nunca «usted» ni «vos».
- Datos fijos: Cita de 1 h = $258.000 COP (presencial en Medellín o en línea). Cita de construcción del plan = obsequio.
  Aviso: «No reemplaza tratamiento médico o psiquiátrico. Lo complementa.» Contacto solo por WhatsApp ({{WA}}).
- Español e inglés deben decir lo mismo y tener la misma estructura.

## SEO (no lo rompas, mejóralo)
- `titulo` ≤ 60 caracteres con la palabra clave al inicio; `descripcion` 140-155 caracteres.
- Un solo h1 por página (lo pone `portada`), luego h2 por lámina, h3 dentro.
- Todo `<img>` con alt descriptivo (vacío solo si es decorativo), width/height, `loading="lazy"` salvo la portada.
- Conserva `faq`, `jsonld_extra`, `imagen`, `wa`, `url`, `menu`.

## Celular primero
Revisa a 390 px de ancho antes que en escritorio. Nada de scroll horizontal (salvo `.deslizar`).
Botones de 44 px o más. Texto de 16 px o más.
