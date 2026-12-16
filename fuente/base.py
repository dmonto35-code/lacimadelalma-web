# -*- coding: utf-8 -*-
"""Datos y piezas comunes del sitio, en español e inglés (v2: menos texto, más fotos).

Para cambiar un texto, edítalo aquí y corre `python3 build.py`.
Marcadores dentro de "cuerpo":
  {{WA}} / {{WA_BLANCO}}  botón de WhatsApp con el mensaje de la página
  {{WA_...}}              botones extra definidos en "wa_extra"
  {{URL:clave}}           enlace a otra página en el mismo idioma
  {{A:ruta}}              archivo estático (img/..., audio/...)
Claves de cada página: url, menu, titulo, descripcion, wa, imagen (para
compartir y precargar), cuerpo, y opcionales jsonld_extra, faq, wa_extra.
"""

WA_NUMERO = "573332366073"

HOTMART = "https://hotmart.com/es/marketplace/especialista/hagsxd-david-montoya-bdhnw/M55ZLBDIB0"
EP2_YT = "https://youtu.be/4dMQZ1jf0EE"
EP2_SP = "https://open.spotify.com/episode/0ygKKmSNsMLLXYjfmtAnuq"
INSTAGRAM = "https://www.instagram.com/lacimadelalma"
TIKTOK = "https://www.tiktok.com/@lacimadelalma"

REDES = [
    ("Instagram", INSTAGRAM),
    ("TikTok", TIKTOK),
    ("YouTube", EP2_YT),
    ("Spotify", EP2_SP),
    ("Hotmart", HOTMART),
]

# Colores de la Identidad 2.0 para alternar (sin morado ni rosa: esos solo viven en la estrella del logo)
COLORES = ["var(--menta)", "var(--salvia)", "var(--durazno)", "var(--amarillo)", "var(--teal)"]

COMUN = {
    "es": {
        "orden_menu": ["sanacion", "espacios", "empresas", "clan", "podcast", "conoceme", "contacto"],
        "cta": "Escríbeme por WhatsApp",
        "cta_corto": "Agenda por WhatsApp",
        "menu": "Menú",
        "saltar": "Saltar al contenido",
        "inicio": "Inicio",
        "otro_idioma": "English",
        "pie_lema": "Sanación Integral con David Montoya.",
        "pie_lugar": "Medellín, Colombia, y en línea para todo el mundo.",
        "pie_paginas": "Páginas",
        "pie_redes": "Sígueme",
        "aviso": "La Sanación Integral no reemplaza tratamiento médico o psiquiátrico. Lo complementa.",
        "legal": "Privacidad y términos",
        "titulo_david": "Sanador Integral",
        "descripcion_negocio": "Sanación Integral 1 a 1, sanación de espacios y acompañamiento a empresas con David Montoya, en Medellín y en línea.",
        "traducido": "",
    },
    "en": {
        "orden_menu": ["sanacion", "espacios", "empresas", "clan", "podcast", "conoceme", "contacto"],
        "cta": "Message me on WhatsApp",
        "cta_corto": "Book on WhatsApp",
        "menu": "Menu",
        "saltar": "Skip to content",
        "inicio": "Home",
        "otro_idioma": "Español",
        "pie_lema": "Integral Healing with David Montoya.",
        "pie_lugar": "Medellín, Colombia, and online worldwide.",
        "pie_paginas": "Pages",
        "pie_redes": "Follow me",
        "aviso": "Integral Healing does not replace medical or psychiatric treatment. It complements it.",
        "legal": "Privacy and terms",
        "titulo_david": "Integral Healer",
        "descripcion_negocio": "One-to-one Integral Healing, space healing and support for companies with David Montoya, in Medellín and online.",
        "traducido": "translated from Spanish",
    },
}

# ---------------------------------------------------------------- testimonios
# (nombre, foto en img/t/ o None, texto ES, texto EN)
T_PERSONAS = [
    ("Tatiana Saldarriaga", "tatiana-saldarriaga",
     "Ir a cita con David es un regalo para el alma, sales livianito. Me ha ayudado a reprogramar mis creencias y superar miedos.",
     "A session with David is a gift for the soul: you walk out feeling light. He helped me reprogram my beliefs and overcome fears."),
    ("Julián Lotero Vélez", "julian-lotero",
     "Luego de la terapia, estoy atravesando tal vez uno de los momentos más lindos de mi vida: tranquilidad, paz y fluidez constante.",
     "After therapy, I'm going through maybe one of the most beautiful moments of my life: calm, peace and constant flow."),
    ("Nicole Mejía", "nicole-mejia",
     "David me ayudó a mejorar la relación con mi mamá y a dejar de verme desde el lugar de la niña dolida.",
     "David helped me improve my relationship with my mother and stop seeing myself as the hurt little girl."),
    ("Sebas Téllez", "sebas-tellez",
     "Es como una guía y un compás que te ayuda a tomar mejores decisiones. Me ha ayudado muchísimo a entender mis emociones.",
     "He is like a guide and a compass that helps you make better decisions. He has helped me so much to understand my emotions."),
    ("Silvia Calle", "silvia-calle",
     "David me ha apoyado en el manejo de mis emociones, emociones que afectan mi salud y que debo aprender a comprender.",
     "David has supported me in managing my emotions, emotions that affect my health and that I need to understand."),
    ("Ana María", "ana-maria",
     "Gracias a David he logrado conocerme a mí misma y saber cuál es mi propósito de vida.",
     "Thanks to David I have come to know myself and my life purpose."),
    ("Sofía Caro", "sofia-caro",
     "David ha sido una persona clave en mi proceso de crecimiento espiritual. Me ha ayudado mucho cuando he necesitado un acompañamiento extra.",
     "David has been a key person in my spiritual growth. He has helped me a lot whenever I needed extra support."),
    ("Aleja Díaz", "aleja-diaz",
     "Mi experiencia con David ha sido fundamental para navegar de una manera consciente y divertida esto que llamamos vida.",
     "My experience with David has been essential to navigate this thing we call life in a conscious and fun way."),
]
T_ESPACIOS = [
    ("Luis Miguel González", None,
     "Me ha traído mucho beneficio trabajar con David en mi hogar: prosperidad, mucho desarrollo y paz.",
     "Working with David on my home has brought me great benefits: prosperity, growth and peace."),
    ("Marce y José", None,
     "Personas densas que trabajaban en nuestro hogar se fueron y recuperamos la seguridad.",
     "Heavy people who worked in our home left, and we felt safe again."),
    ("Manuela Valderrama", None,
     "Logramos vender una propiedad que llevaba 2 años sin moverse comercialmente. ¡Gracias!",
     "We sold a property that hadn't moved for 2 years. Thank you!"),
]

LOGOS = [
    ("ingenieria-hospitalaria", "Ingeniería Hospitalaria"), ("colmedicos", "Colmédicos"), ("metalandes", "Metalandes"),
    ("vatium", "Vatium"), ("pintufresh", "Pintufresh"), ("maper", "Maper"), ("masif", "Masif"),
    ("el-portal", "El Portal Repostería Fina"), ("o-lab", "ö-lab"), ("luces", "Luces"),
    ("ca-cerramientos", "CA Cerramientos Arquitectónicos"), ("colegio-madrid-campestre", "Colegio Madrid Campestre"),
    ("somos-mayor", "Somos Mayor"), ("bookstore-9-3-4", "9 3/4 Bookstore + Café"),
]


def testimonios(lista, idioma, cuantos=None, desde=0):
    """Testimonios con foto. En celular se deslizan de lado; en escritorio, rejilla de 3."""
    i = 2 if idioma == "es" else 3
    nota = "" if idioma == "es" else f'<span class="nota">({COMUN["en"]["traducido"]})</span>'
    items = lista[desde:desde + cuantos] if cuantos else lista
    html = []
    for n, t in enumerate(items):
        foto = (f'<img src="{{{{A:img/t/{t[1]}.webp}}}}" alt="" width="72" height="72" loading="lazy">'
                if t[1] else "")
        html.append(
            f'<figure class="testimonio" style="--c:{COLORES[(n + desde) % 4]}"><blockquote>{t[i]}</blockquote>'
            f'<figcaption>{foto}<span>{t[0]}{nota}</span></figcaption></figure>'
        )
    pista = "Desliza para ver más" if idioma == "es" else "Swipe to see more"
    extra = f'<p class="pista">{pista}</p>' if len(items) > 1 else ""
    return '<div class="testimonios deslizar">' + "".join(html) + "</div>" + extra


# Proporción ancho/alto de cada logo (archivos *-t.webp: una tinta, recortados).
_PROP_LOGOS = {}


def _proporcion(slug):
    if slug not in _PROP_LOGOS:
        import os
        import struct
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "img", "logos", slug + "-t.webp")
        w = h = 1
        with open(ruta, "rb") as f:
            d = f.read(40)
        if d[12:16] == b"VP8X":
            w = 1 + int.from_bytes(d[24:27], "little"); h = 1 + int.from_bytes(d[27:30], "little")
        elif d[12:16] == b"VP8L":
            b = int.from_bytes(d[21:25], "little"); w = (b & 0x3FFF) + 1; h = ((b >> 14) & 0x3FFF) + 1
        elif d[12:16] == b"VP8 ":
            w, h = struct.unpack("<HH", d[26:30]); w &= 0x3FFF; h &= 0x3FFF
        _PROP_LOGOS[slug] = (w, h)
    return _PROP_LOGOS[slug]


# Logos de trazo fino que necesitan un poco más de tamaño para pesar igual que los demás
_AJUSTE = {"ingenieria-hospitalaria": 1.45, "o-lab": 1.15, "el-portal": 1.1}


def logos():
    """Logos en una tinta, en celdas iguales. La altura sale de la proporción de cada logo
    para que todos pesen lo mismo a la vista (área parecida)."""
    items = []
    for s, n in LOGOS:
        w, h = _proporcion(s)
        r = w / h
        alto = max(26, min(72, round(58 / r ** 0.5 * _AJUSTE.get(s, 1))))
        items.append(f'<li><img src="{{{{A:img/logos/{s}-t.webp}}}}" alt="{n}" width="{w}" height="{h}" '
                     f'style="--h:{alto}px" loading="lazy"></li>')
    return '<ul class="logos">' + "".join(items) + "</ul>"


ESCALONES = {
    "es": [("Momento 0", "Sanar tu energía"), ("Base", "Habitarte"), ("Escalón 1", "Procesar el pasado y Sanar"), ("Escalón 2", "Armonizar tus vínculos"),
           ("Escalón 3", "Despertar tus dones"), ("Escalón 4", "Acompañar a otros")],
    "en": [("Moment 0", "Heal your energy"), ("Base", "Inhabit yourself"), ("Step 1", "Process the past and heal"), ("Step 2", "Harmonize your bonds"),
           ("Step 3", "Awaken your gifts"), ("Step 4", "Accompany others")],
}


# Una línea que explica cada escalón (se muestra en Sanación Integral).
ESCALONES_TXT = {
    "es": ["Limpiar tu campo y equilibrar tus chakras, para que tengas fuerza para empezar.",
           "Volver a tu cuerpo y salir del piloto automático.",
           "Elaborar tus duelos, sanar tu autoestima, tus heridas de infancia y tus traumas.",
           "Poner límites y dejar de cargar con todos.",
           "Construir tu soberanía energética y activar tu poder sutil, para usarlo con armonía.",
           "Formarte como terapeuta para acompañar a otros."],
    "en": ["Clearing your field and balancing your chakras, so you have the strength to begin.",
           "Coming back to your body and out of autopilot.",
           "Working through your grief, healing your self-esteem, your childhood wounds and your traumas.",
           "Setting boundaries and no longer carrying everyone.",
           "Building your energetic sovereignty and activating your subtle power, to use it in harmony.",
           "Training as a therapist to accompany others."],
}


def camino(idioma, con_texto=False):
    """Los escalones del método: suben de verdad (en celular cada uno se corre a la derecha).
    con_texto=True agrega la línea que explica cada escalón."""
    colores = ["var(--claro)", "var(--menta)", "var(--salvia)", "var(--amarillo)", "var(--durazno)", "var(--teal)"]
    txt = ESCALONES_TXT[idioma] if con_texto else [""] * len(ESCALONES[idioma])
    clase = "camino con-texto" if con_texto else "camino"
    return f'<ol class="{clase}">' + "".join(
        f'<li style="--c:{colores[n]}"><span class="num">{a}</span><h3>{b}</h3>'
        + (f"<p>{txt[n]}</p>" if txt[n] else "") + "</li>"
        for n, (a, b) in enumerate(ESCALONES[idioma])
    ) + "</ol>"


def portada(ante, titulo, lead, foto=None, alt="", clase="", acciones="{{WA}}", posicion="center 25%", extra=""):
    """Portada de cada página. clase: "" (menta), "salvia", "durazno" o "papel".
    Sin foto queda en papel con la textura de hojas y el sello arriba."""
    sello = '<img class="sello" src="{{A:img/sello.webp}}" alt="" width="132" height="132">'
    ante_html = f'<span class="antetitulo">{ante}</span>' if ante else ""
    if foto:
        arte = (f'<div class="foto"><img src="{{{{A:img/{foto}.webp}}}}" alt="{alt}" width="1000" height="1245" '
                f'fetchpriority="high" style="object-position:{posicion}"></div>')
    else:
        arte = ""
        clase += " solo-texto"
    return f"""
<section class="portada {clase}">
  <div class="envoltura">
    {arte}
    <div class="texto">
      {sello}
      {ante_html}
      <h1>{titulo}</h1>
      <p class="lead">{lead}</p>
      <div class="acciones">{acciones}</div>
      {extra}
    </div>
  </div>
</section>
"""


def cierre(titulo, texto, foto, alt, boton="{{WA}}", posicion="center 30%", antes=""):
    """Lámina final: foto + llamado a escribir por WhatsApp, sobre durazno.
    antes: HTML opcional encima del título (por ejemplo, una cita de David)."""
    return f"""
<section class="cierre">
  <div class="envoltura">
    <div class="foto"><img src="{{{{A:img/{foto}.webp}}}}" alt="{alt}" width="1000" height="1000" loading="lazy" style="object-position:{posicion}"></div>
    <div class="texto">
      {antes}
      <h2>{titulo}</h2>
      <p class="lead">{texto}</p>
      <div class="acciones">{boton}</div>
    </div>
  </div>
</section>
"""


def foto_ancha(foto, alt, posicion="center"):
    """Foto a sangre entre dos láminas."""
    return (f'<figure class="foto-ancha"><img src="{{{{A:img/{foto}.webp}}}}" alt="{alt}" width="1600" height="900" '
            f'loading="lazy" style="object-position:{posicion}"></figure>')


_FLECHA = ('<span class="circ" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
           'stroke-width="1.6"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>')


def fila_indice(clave, foto, titulo, texto, posicion="center"):
    """Una fila del índice de caminos: miniatura, título, una línea y flecha en círculo."""
    return (f'<li><a href="{{{{URL:{clave}}}}}"><img src="{{{{A:img/{foto}.webp}}}}" alt="" width="88" height="108" '
            f'loading="lazy" style="object-position:{posicion}"><div><h3>{titulo}</h3><p>{texto}</p></div>{_FLECHA}</a></li>')


# Cuántos espacios (casas, oficinas, locales) se han sanado. Pendiente: lo confirma David.
# Mientras sea None, la franja de cifras muestra solo tres.
ESPACIOS_SANADOS = None


def cifras(idioma):
    t = {"es": [("15", "años de camino"), ("1.500", "personas acompañadas"), ("+50", "empresas")],
         "en": [("15", "years on this path"), ("1,500", "people accompanied"), ("50+", "companies")]}[idioma]
    if ESPACIOS_SANADOS:
        t = t + [(ESPACIOS_SANADOS, "espacios sanados" if idioma == "es" else "spaces healed")]
    clase = "cifras cuatro" if len(t) == 4 else "cifras"
    return (f'<section class="cifras-banda"><div class="envoltura {clase}">'
            + "".join(f"<div><strong>{a}</strong><span>{b}</span></div>" for a, b in t) + "</div></section>")


def cuerpos(idioma):
    t = {"es": ["Físico", "Emocional", "Mental", "Energético"], "en": ["Physical", "Emotional", "Mental", "Energetic"]}[idioma]
    return '<div class="cuerpos">' + "".join(f"<div>{n}</div>" for n in t) + "</div>"


def servicio(clave, foto, alt, titulo, texto, color):
    """Tarjeta de servicio con foto; va dentro de <div class="servicios deslizar">."""
    return (f'<a class="servicio" href="{{{{URL:{clave}}}}}" style="--c:{color}">'
            f'<img src="{{{{A:img/{foto}.webp}}}}" alt="{alt}" width="900" height="990" loading="lazy">'
            f'<div><h3>{titulo}</h3><p>{texto}</p></div></a>')
