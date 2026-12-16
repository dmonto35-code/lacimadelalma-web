# -*- coding: utf-8 -*-
"""Página «conoceme» (español e inglés).

Pieza memorable: su historia contada con fotos recientes (retrato, Perú, cascada, cima) y en su voz.
"""
from base import *  # noqa: F401,F403

_SITIO = "https://lacimadelalma.com"


def _pagina(url, nombre, descripcion, idioma):
    return {
        "@type": "AboutPage",
        "url": _SITIO + url,
        "name": nombre,
        "description": descripcion,
        "inLanguage": idioma,
        "mainEntity": {"@id": _SITIO + "/#david"},
    }


def _fotos(t):
    fotos = [("montana", 1800, 1200, "center 60%", "ancha"), ("cascada", 1000, 1333, "center 40%", ""),
             ("muro-inca", 1400, 1050, "center 35%", "")]
    return '<div class="historia-fotos">' + "".join(
        f'<figure class="{c}"><img src="{{{{A:img/{f}.webp}}}}" alt="{alt}" width="{w}" height="{h}" loading="lazy" '
        f'style="object-position:{p}"><figcaption>{cap}</figcaption></figure>'
        for (f, w, h, p, c), (alt, cap) in zip(fotos, t["fotos"])) + "</div>"


def _cuerpo(t):
    return portada(
        "", t["h1"], t["lead"], "sacsayhuaman", t["alt_portada"], clase="papel",
        acciones=f'{{{{WA}}}}<a class="enlace-flecha" href="#{t["ancla"]}">{t["escuchar"]}</a>', posicion="center 45%"
    ) + cifras(t["idioma"]) + f"""
<section class="f-menta">
  <div class="envoltura dos-col">
    <figure class="retrato"><img src="{{{{A:img/retrato.webp}}}}" alt="{t["alt_retrato"]}" width="900" height="1444" loading="lazy"></figure>
    <div>
      <h2>{t["h2_camino"]}</h2>
      <p class="lead">{t["lead_camino"]}</p>
      <ol class="pasos">{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["camino"])}</ol>
    </div>
  </div>
</section>

<section class="f-claro">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["h2_hoy"]}</h2><p class="lead">{t["lead_hoy"]}</p></div>
    {_fotos(t)}
  </div>
</section>

<section class="f-salvia" id="{t["ancla"]}">
  <div class="envoltura dos-col arriba">
    <div class="audio">
      <h2>{t["h2_audio"]}</h2>
      <p>{t["audio"]}</p>
      <audio controls preload="none" src="{{{{A:audio/mi-historia-2023.mp3}}}}"></audio>
      <p class="nota">{t["nota_audio"]}</p>
    </div>
    <div>
      <h2>{t["h2_creo"]}</h2>
      <ul class="lista-check">{"".join(f"<li>{c}</li>" for c in t["creo"])}</ul>
      <p class="nota">{t["formacion"]}</p>
      <a class="enlace-flecha" href="{{{{URL:sanacion}}}}">{t["link_sanacion"]}</a>
    </div>
  </div>
</section>
""" + cierre(t["h2_cierre"], t["cierre"], "david-cuenco", t["alt_cierre"], posicion="center 25%")


_ES = {
    "idioma": "es", "ancla": "mi-historia",
    "h1": "Hola, soy David. También sentía demasiado.",
    "lead": "Fui un ser muy sensible sin herramientas, y sufrí mucho. Por eso hago lo que hago.",
    "alt_portada": "David Montoya de pie, con morral, frente a las enormes piedras del muro inca de Sacsayhuamán en Cusco",
    "alt_retrato": "Retrato de David Montoya riendo, con camisa blanca de lino",
    "escuchar": "Escucha mi historia",
    "h2_camino": "Lo que me trajo hasta aquí",
    "lead_camino": "Creé La Cima del Alma para que tú no tengas que hacerlo sol@.",
    "camino": [("El duelo", "Perdí a mi mejor amigo y a mi papá."),
               ("El reiki", "Encontré por fin herramientas para lo que sentía."),
               ("2017", "Dejé el mundo corporativo para seguir mi llamado.")],
    "h2_hoy": "Lo que enseño, lo vivo primero",
    "lead_hoy": "Ver cómo estas habilidades cambian la vida de una persona es aire de propósito para mi alma.",
    "fotos": [("David Montoya y un amigo sentados en una cima, entre montañas de roca", "En la cima, con un amigo."),
              ("Selfie de David Montoya sonriendo frente a una cascada en medio del bosque", "Agua, piedra y silencio."),
              ("Selfie de David Montoya con gorra frente a un muro inca en Perú", "Perú, en las piedras incas.")],
    "link_sanacion": "Así trabajo",
    "h2_audio": "Mi historia, en mi voz",
    "audio": "Quise contarte mi historia en mi propia voz, más que en un texto, para volver este un momento más íntimo.",
    "nota_audio": "Grabado en 2023.",
    "h2_creo": "Lo que creo",
    "creo": ["Para mí, las emociones son aliadas.", "Para mí, el punto medio es no reprimir ni desbordarse.",
             "Si estás ansios@, hay algo importante que estás dejando de priorizar.",
             "Te guío para que tú tengas la autoridad sobre tu vida."],
    "formacion": "Formación: Integración Personal del Ser, Manos para Sanar y Reiki, entre otras.",
    "h2_cierre": "¿Te viste en mi historia?",
    "cierre": "Escríbeme. Lo que sientes también tiene camino.",
    "alt_cierre": "David Montoya meditando con un cuenco tibetano",
}

_EN = {
    "idioma": "en", "ancla": "my-story",
    "h1": "Hi, I'm David. I used to feel too much, too.",
    "lead": "I was a very sensitive person with no tools, and I suffered a lot. That's why I do what I do.",
    "alt_portada": "David Montoya standing with a backpack in front of the huge stones of the Sacsayhuamán Inca wall in Cusco",
    "alt_retrato": "Portrait of David Montoya laughing, in a white linen shirt",
    "escuchar": "Listen to my story",
    "h2_camino": "What brought me here",
    "lead_camino": "I created La Cima del Alma so you don't have to do it alone.",
    "camino": [("Grief", "I lost my best friend and my father."),
               ("Reiki", "I finally found tools for what I was feeling."),
               ("2017", "I left the corporate world to follow my calling.")],
    "h2_hoy": "What I teach, I live first",
    "lead_hoy": "Seeing how these skills change a person's life is a breath of purpose for my soul.",
    "fotos": [("David Montoya and a friend sitting on a summit, among rocky mountains", "On the summit, with a friend."),
              ("Selfie of David Montoya smiling in front of a waterfall in the forest", "Water, stone and silence."),
              ("Selfie of David Montoya in a cap in front of an Inca wall in Peru", "Peru, among the Inca stones.")],
    "link_sanacion": "How I work",
    "h2_audio": "My story, in my voice",
    "audio": "I wanted to tell you my story in my own voice rather than in writing, to make this a more intimate moment. In Spanish.",
    "nota_audio": "Recorded in 2023.",
    "h2_creo": "What I believe",
    "creo": ["For me, emotions are allies.", "For me, the middle point means neither repressing nor overflowing.",
             "If you're anxious, there's something important you're not prioritizing.",
             "I guide you so that you hold the authority over your life."],
    "formacion": "Training: Integración Personal del Ser, Manos para Sanar and Reiki, among others.",
    "h2_cierre": "Did you see yourself in my story?",
    "cierre": "Message me. What you feel has a way forward too.",
    "alt_cierre": "David Montoya meditating with a Tibetan singing bowl",
}

_DESC_ES = "Soy David Montoya, Sanador Integral en Medellín. Fui un ser sensible sin herramientas y sufrí mucho. Escucha mi historia y por qué creé La Cima del Alma."
_DESC_EN = "I'm David Montoya, an Integral Healer in Medellín. I was a sensitive person with no tools and suffered a lot. Hear my story and why I created my practice."

# ----------------------------------------------------------------- CONÓCEME
PAGINA = {
    "es": {
        "url": "/conoceme/",
        "menu": "Conóceme",
        "titulo": "David Montoya, Sanador Integral en Medellín · Mi historia",
        "descripcion": _DESC_ES,
        "wa": "Hola David, leí tu historia en la web y quiero pedir una cita.",
        "imagen": "img/sacsayhuaman.jpg",
        "jsonld_extra": _pagina("/conoceme/", "Conóceme: la historia de David Montoya", _DESC_ES, "es"),
        "cuerpo": _cuerpo(_ES),
    },
    "en": {
        "url": "/en/about/",
        "menu": "About me",
        "titulo": "David Montoya, Integral Healer in Medellín · My story",
        "descripcion": _DESC_EN,
        "wa": "Hi David, I read your story on the website and I'd like to book a session.",
        "imagen": "img/sacsayhuaman.jpg",
        "jsonld_extra": _pagina("/en/about/", "About David Montoya", _DESC_EN, "en"),
        "cuerpo": _cuerpo(_EN),
    },
}
