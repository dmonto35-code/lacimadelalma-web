# -*- coding: utf-8 -*-
"""Página «inicio» (español e inglés).

v4 «Sobria», recortada el 16/12 con el consejo (de 12 a 7 bloques): una sola
estructura para los dos idiomas (la arma `_cuerpo`).
Orden: portada · cifras · frases (cada una abre WhatsApp) · qué es ·
cómo empezamos (1 a 1 + 3 pasos) · testimonios · otros caminos · cierre (montaña + cita).
Los logos viven en Empresas, la escalera del método en Sanación y el episodio en Podcast.
"""
from urllib.parse import quote

from base import *  # noqa: F401,F403


TXT = {
    "es": {
        "ante": "Si sientes mucho y cargas mucho, estás en el lugar correcto.",
        "h1": "Aquí no tienes que ser fuerte. Solo tienes que ser tú.",
        "lead": "Te acompaño a ir a la raíz de lo que cargas. No es rápido ni fácil, pero no lo vas a hacer sol@.",
        "alt_portada": "David Montoya, Sanador Integral, de pie frente a un muro de piedra inca en Sacsayhuamán",
        "ancla": "que-es", "ancla_txt": "Descubre qué es un Sanador Integral",
        "dato": "<strong>Primera cita de 1 hora: $258.000.</strong> En Medellín o en línea.",
        "frases_h2": "Quizás llegas diciendo…",
        "frases": ["«No sé poner límites.»", "«Me exijo demasiado.»",
                   "«Estoy agotad@ y no sé por qué.»", "«Es que yo soy la mamá de todos mis amigos.»"],
        "cita": "Resistirse cansa. La vida fluye cuando esa misma energía la usamos para hacer lo que estábamos posponiendo.<footer>David Montoya</footer>",
        "que_h2": "¿Qué es un Sanador Integral?",
        "que_lead": "Alguien que trabaja tus 4 cuerpos a la vez. No solo entiendes tu patrón: lo sueltas.",
        "alt_que": "Retrato de David Montoya riendo, con camisa blanca",
        "que_link": "Así trabajo",
        "cam_h2": "Cómo empezamos",
        "cam_lead": "Todos los caminos empiezan con una conversación.",
        "dest_etiqueta": "El camino principal",
        "dest_h3": "Sanación Integral 1 a 1",
        "dest_txt": "Una hora para leer tu energía y ver qué te pesa. Así son los pasos:",
        "dest_alt": "David Montoya tocando un cuenco tibetano en una sesión",
        "dest_link": "Ver cómo es el proceso",
        "filas": [
            ("clan", "grupo-peru", "El Clan", "Clases y círculos en grupos pequeños.", "center 40%"),
            ("espacios", "suculenta-cuarzo", "Sanación de espacios", "Tu casa y tu oficina también tienen alma.", "center"),
            ("empresas", "velas", "Empresas", "Lectura energética y talleres para tu equipo. Más de 50 empresas desde 2018.", "center"),
            ("podcast", "ep2-obsesiones", "Podcast Tu Punto Medio", "¿Prefieres escucharme primero?", "center"),
        ],
        "otros_h2": "Otros caminos",
        "frases_pista": "Toca la frase que más se parezca a ti y escríbeme con ella.",
        "frase_wa": "Hola David, vengo de tu página web. Me identifico con esta frase: ",
        "test_h2": "Lo que cuentan después",
        "pasos": [
            ("Me escribes", "Por WhatsApp, con tus palabras."),
            ("Primera cita de 1 hora", "$258.000 COP, en Medellín o en línea. Leemos tu energía."),
            ("Tu plan, de obsequio", "Si seguimos, la cita para armar tu plan de 5, 7 o 9 sesiones te la regalo."),
        ],
        "cierre_h2": "No tienes que tenerlo claro para escribirme.",
        "cierre_txt": "Cuéntame qué te pasa y vemos juntos por dónde empezar.",
        "cierre_alt": "David Montoya y un amigo sentados en la cima de una montaña en Perú",
    },
    "en": {
        "ante": "If you feel a lot and carry a lot, you're in the right place.",
        "h1": "Here you don't have to be strong. You just have to be you.",
        "lead": "I walk with you to the root of what you carry. It isn't quick or easy, but you won't do it alone.",
        "alt_portada": "David Montoya, Integral Healer, standing in front of an Inca stone wall in Sacsayhuamán",
        "ancla": "what", "ancla_txt": "Discover what an Integral Healer is",
        "dato": "<strong>First 1-hour session: COP 258,000.</strong> In Medellín or online.",
        "frases_h2": "Maybe you arrive saying…",
        "frases": ["“I can't set boundaries.”", "“I demand too much of myself.”",
                   "“I'm exhausted and I don't know why.”", "“But I'm the mom of all my friends.”"],
        "cita": "Resisting is tiring. Life flows when we use that same energy to do what we kept putting off.<footer>David Montoya</footer>",
        "que_h2": "What is an Integral Healer?",
        "que_lead": "Someone who works with your 4 bodies at once. You don't just understand your pattern: you release it.",
        "alt_que": "Portrait of David Montoya laughing, in a white shirt",
        "que_link": "How I work",
        "cam_h2": "How we begin",
        "cam_lead": "Every path starts with a conversation.",
        "dest_etiqueta": "The main path",
        "dest_h3": "One-to-one Integral Healing",
        "dest_txt": "One hour to read your energy and see what weighs on you. These are the steps:",
        "dest_alt": "David Montoya playing a Tibetan singing bowl in a session",
        "dest_link": "See how the process works",
        "filas": [
            ("clan", "grupo-peru", "The Clan", "Classes and circles in small groups.", "center 40%"),
            ("espacios", "suculenta-cuarzo", "Space healing", "Your home and office have a soul too.", "center"),
            ("empresas", "velas", "Companies", "Energy reading and workshops for your team. More than 50 companies since 2018.", "center"),
            ("podcast", "ep2-obsesiones", "Tu Punto Medio podcast", "Would you rather listen to me first? (in Spanish)", "center"),
        ],
        "otros_h2": "Other paths",
        "frases_pista": "Tap the one that sounds most like you and message me with it.",
        "frase_wa": "Hi David, I found your website. This sounds like me: ",
        "test_h2": "What people say afterwards",
        "pasos": [
            ("You message me", "On WhatsApp, in your own words."),
            ("A first 1-hour session", "COP 258,000, in Medellín or online. We read your energy."),
            ("Your plan, as a gift", "If we continue, the session to build your plan of 5, 7 or 9 sessions is on me."),
        ],
        "cierre_h2": "You don't need to have it all clear to message me.",
        "cierre_txt": "Tell me what's going on and we'll see together where to begin.",
        "cierre_alt": "David Montoya and a friend sitting on a mountain top in Peru",
    },
}


def _frases(t):
    """Cada frase abre WhatsApp con el mensaje ya escrito."""
    def limpia(f):
        return f.strip("«»“”")
    return "".join(
        f'<li><a href="https://wa.me/{WA_NUMERO}?text={quote(t["frase_wa"] + limpia(f))}" target="_blank" rel="noopener">{f}</a></li>'
        for f in t["frases"])


def _cuerpo(i):
    t = TXT[i]
    filas = "".join(fila_indice(*f) for f in t["filas"])
    pasos = "".join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in t["pasos"])
    cita = f'<blockquote class="cita-cierre">{t["cita"]}</blockquote>'
    return (
        portada(t["ante"], t["h1"], t["lead"], "sacsayhuaman", t["alt_portada"],
                acciones=f'{{{{WA}}}}<a class="enlace-flecha" href="#{t["ancla"]}">{t["ancla_txt"]}</a>',
                posicion="center 40%", extra=f'<p class="dato-cita">{t["dato"]}</p>')
        + cifras(i) + f"""
<section class="f-durazno">
  <div class="envoltura">
    <h2>{t["frases_h2"]}</h2>
    <ul class="frases tocables">{_frases(t)}</ul>
    <p class="frases-pista">{t["frases_pista"]}</p>
  </div>
</section>

<section id="{t["ancla"]}" class="f-claro">
  <div class="envoltura dos-col">
    <figure class="retrato"><img src="{{{{A:img/retrato.webp}}}}" alt="{t["alt_que"]}" width="900" height="1444" loading="lazy"></figure>
    <div>
      <h2>{t["que_h2"]}</h2>
      <p class="lead">{t["que_lead"]}</p>
      {cuerpos(i)}
      <a class="enlace-flecha" href="{{{{URL:sanacion}}}}">{t["que_link"]}</a>
    </div>
  </div>
</section>

<section class="f-papel">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["cam_h2"]}</h2><p class="lead">{t["cam_lead"]}</p></div>
    <div class="destacado">
      <div class="foto"><img src="{{{{A:img/david-cuenco.webp}}}}" alt="{t["dest_alt"]}" width="1000" height="1245" loading="lazy" style="object-position:center 35%"></div>
      <div>
        <span class="etiqueta">{t["dest_etiqueta"]}</span>
        <h3>{t["dest_h3"]}</h3>
        <p>{t["dest_txt"]}</p>
        <ol class="pasos">{pasos}</ol>
        <div class="acciones">{{{{WA}}}}<a class="enlace-flecha" href="{{{{URL:sanacion}}}}">{t["dest_link"]}</a></div>
      </div>
    </div>
  </div>
</section>

<section class="f-menta">
  <div class="envoltura">
    <div class="cabeza sola"><h2>{t["test_h2"]}</h2></div>
    {testimonios(T_PERSONAS, i, 6)}
  </div>
</section>

<section class="f-claro">
  <div class="envoltura">
    <div class="cabeza sola"><h2>{t["otros_h2"]}</h2></div>
    <ul class="indice filas cuatro">{filas}</ul>
  </div>
</section>
""" + cierre(t["cierre_h2"], t["cierre_txt"], "montana", t["cierre_alt"], posicion="50% 45%", antes=cita)
    )


PAGINA = {
    "es": {
        "url": "/",
        "menu": "Inicio",
        "titulo": "Sanador Integral en Medellín y en línea | David Montoya",
        "descripcion": "Sanación Integral 1 a 1 con David Montoya, Sanador Integral en Medellín y en línea. Vamos a la raíz de lo que cargas para que, por fin, puedas soltarlo.",
        "wa": "Hola David, vengo de tu página web y quiero pedir una primera cita.",
        "imagen": "img/sacsayhuaman.jpg",
        "cuerpo": _cuerpo("es"),
    },
    "en": {
        "url": "/en/",
        "menu": "Home",
        "titulo": "Integral Healer in Medellín and online | David Montoya",
        "descripcion": "One-to-one Integral Healing with David Montoya, Integral Healer in Medellín and online. We go to the root of what you carry so you can finally let it go.",
        "wa": "Hi David, I found your website and I'd like to book a first session.",
        "imagen": "img/sacsayhuaman.jpg",
        "cuerpo": _cuerpo("en"),
    },
}
