# -*- coding: utf-8 -*-
"""Página «inicio» (español e inglés).

v4 «Sobria»: una sola estructura para los dos idiomas (la arma `_cuerpo`).
Orden: portada · cifras · frases (noche) · qué es · caminos (1 a 1 destacado) ·
testimonios · empresas · franja de foto · empresas · camino · pasos · podcast · cierre.
"""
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
        "cam_h2": "Por dónde empezar",
        "cam_lead": "Todos los caminos empiezan con una conversación.",
        "dest_etiqueta": "El camino principal",
        "dest_h3": "Sanación Integral 1 a 1",
        "dest_txt": "Una hora para leer tu energía y ver qué te pesa. Si seguimos, la cita para armar tu plan de 5, 7 o 9 sesiones te la regalo.",
        "dest_alt": "David Montoya tocando un cuenco tibetano en una sesión",
        "dest_link": "Ver cómo es el proceso",
        "filas": [
            ("clan", "grupo-peru", "El Clan", "Clases y círculos en grupos pequeños.", "center 40%"),
            ("espacios", "suculenta-cuarzo", "Sanación de espacios", "Tu casa y tu oficina también tienen alma.", "center"),
            ("empresas", "velas", "Empresas", "Lectura energética y talleres para tu equipo.", "center"),
        ],
        "test_h2": "Lo que cuentan después",
        "esp_h2": "También sanamos espacios",
        "esp_lead": "Casas, oficinas y locales que vuelven a sentirse livianos.",
        "esp_alt": "Matera con suculentas y un cuarzo en un jardín",
        "esp_link": "Sanación de espacios",
        "logos_h2": "He acompañado a más de 50 empresas desde 2018",
        "banda_alt": "David Montoya y un amigo sentados en la cima de una montaña en Perú",
        "camino_h2": "El camino tiene un orden",
        "camino_lead": "Nadie sube al mismo ritmo. Empiezas en el escalón donde estás hoy, y a veces toca volver a uno anterior, y está bien.",
        "pasos_h2": "Así empezamos",
        "pasos": [
            ("Me escribes", "Por WhatsApp, con tus palabras."),
            ("Primera cita de 1 hora", "$258.000 COP, en Medellín o en línea. Leemos tu energía."),
            ("Tu plan, de obsequio", "Si seguimos, la cita para armar tu plan te la regalo."),
        ],
        "pod_ante": "Podcast Tu Punto Medio",
        "pod_h2": "Obsesiones: ¿por qué no soy disciplinado con mis sueños?",
        "pod_lead": "Con Sebastián U. Chinkovsky.",
        "pod_alt": "Miniatura del episodio Obsesiones del podcast Tu Punto Medio",
        "pod_yt": "Ver en YouTube", "pod_sp": "Escuchar en Spotify",
        "cierre_h2": "No tienes que tenerlo claro para escribirme.",
        "cierre_txt": "Cuéntame qué te pasa y vemos juntos por dónde empezar.",
        "cierre_alt": "David Montoya sonriendo frente a las montañas de Machu Picchu",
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
        "cam_h2": "Where to begin",
        "cam_lead": "Every path starts with a conversation.",
        "dest_etiqueta": "The main path",
        "dest_h3": "One-to-one Integral Healing",
        "dest_txt": "One hour to read your energy and see what weighs on you. If we continue, the session to build your plan of 5, 7 or 9 sessions is on me.",
        "dest_alt": "David Montoya playing a Tibetan singing bowl in a session",
        "dest_link": "See how the process works",
        "filas": [
            ("clan", "grupo-peru", "The Clan", "Classes and circles in small groups.", "center 40%"),
            ("espacios", "suculenta-cuarzo", "Space healing", "Your home and office have a soul too.", "center"),
            ("empresas", "velas", "Companies", "Energy reading and workshops for your team.", "center"),
        ],
        "test_h2": "What people say afterwards",
        "esp_h2": "We heal spaces too",
        "esp_lead": "Homes, offices and shops that feel light again.",
        "esp_alt": "Planter with succulents and a quartz crystal in a garden",
        "esp_link": "Space healing",
        "logos_h2": "I've worked with more than 50 companies since 2018",
        "banda_alt": "David Montoya and a friend sitting on a mountain top in Peru",
        "camino_h2": "The path has an order",
        "camino_lead": "Nobody climbs at the same pace. You start on the step where you are today, and sometimes you go back to an earlier one, and that's fine.",
        "pasos_h2": "How we begin",
        "pasos": [
            ("You message me", "On WhatsApp, in your own words."),
            ("A first 1-hour session", "COP 258,000, in Medellín or online. We read your energy."),
            ("Your plan, as a gift", "If we continue, the session to build your plan is on me."),
        ],
        "pod_ante": "Tu Punto Medio podcast (in Spanish)",
        "pod_h2": "Obsessions: why am I not disciplined with my dreams?",
        "pod_lead": "With Sebastián U. Chinkovsky.",
        "pod_alt": "Thumbnail of the Obsessions episode of the Tu Punto Medio podcast",
        "pod_yt": "Watch on YouTube", "pod_sp": "Listen on Spotify",
        "cierre_h2": "You don't need to have it all clear to message me.",
        "cierre_txt": "Tell me what's going on and we'll see together where to begin.",
        "cierre_alt": "David Montoya smiling in front of the mountains of Machu Picchu",
    },
}


def _testimonios_espacios(i):
    idx = 2 if i == "es" else 3
    return "".join(f'<li><blockquote>{t[idx]}</blockquote><span>{t[0]}</span></li>' for t in T_ESPACIOS)


def _cuerpo(i):
    t = TXT[i]
    frases = "".join(f"<li>{f}</li>" for f in t["frases"])
    filas = "".join(fila_indice(*f) for f in t["filas"])
    pasos = "".join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in t["pasos"])
    return (
        portada(t["ante"], t["h1"], t["lead"], "sacsayhuaman", t["alt_portada"],
                acciones=f'{{{{WA}}}}<a class="enlace-flecha" href="#{t["ancla"]}">{t["ancla_txt"]}</a>',
                posicion="center 40%", extra=f'<p class="dato-cita">{t["dato"]}</p>')
        + cifras(i) + f"""
<section class="f-durazno">
  <div class="envoltura">
    <h2>{t["frases_h2"]}</h2>
    <ul class="frases">{frases}</ul>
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
        <p class="dato-cita">{t["dato"]}</p>
        <div class="acciones">{{{{WA}}}}<a class="enlace-flecha" href="{{{{URL:sanacion}}}}">{t["dest_link"]}</a></div>
      </div>
    </div>
    <ul class="indice filas">{filas}</ul>
  </div>
</section>

<section class="f-menta">
  <div class="envoltura">
    <div class="cabeza sola"><h2>{t["test_h2"]}</h2></div>
    {testimonios(T_PERSONAS, i, 6)}
  </div>
</section>

<section class="f-papel">
  <div class="envoltura">
    <div class="cabeza sola"><h2>{t["logos_h2"]}</h2></div>
    {logos()}
  </div>
</section>

<figure class="banda"><img src="{{{{A:img/montana.webp}}}}" alt="{t["banda_alt"]}" width="1800" height="1200" loading="lazy" style="object-position:50% 45%"><blockquote>{t["cita"]}</blockquote></figure>

<section class="f-claro">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["camino_h2"]}</h2><p class="lead">{t["camino_lead"]}</p></div>
    {camino(i)}
  </div>
</section>

<section class="f-menta">
  <div class="envoltura">
    <div class="cabeza sola"><h2>{t["pasos_h2"]}</h2></div>
    <ol class="pasos">{pasos}</ol>
    <div class="acciones">{{{{WA}}}}</div>
  </div>
</section>

<section class="f-claro">
  <div class="envoltura dos-col">
    <a class="episodio-portada" href="{EP2_YT}" target="_blank" rel="noopener"><img src="{{{{A:img/ep2-obsesiones.webp}}}}" alt="{t["pod_alt"]}" width="1280" height="720" loading="lazy"></a>
    <div>
      <span class="antetitulo">{t["pod_ante"]}</span>
      <h2>{t["pod_h2"]}</h2>
      <p class="lead">{t["pod_lead"]}</p>
      <div class="plataformas"><a class="enlace-flecha" href="{EP2_YT}" target="_blank" rel="noopener">{t["pod_yt"]}</a><a class="enlace-flecha" href="{EP2_SP}" target="_blank" rel="noopener">{t["pod_sp"]}</a></div>
    </div>
  </div>
</section>
""" + cierre(t["cierre_h2"], t["cierre_txt"], "machu-picchu", t["cierre_alt"], posicion="40% 50%")
    )


PAGINA = {
    "es": {
        "url": "/",
        "menu": "Inicio",
        "titulo": "La Cima del Alma | David Montoya, Sanador Integral en Medellín y en línea",
        "descripcion": "La Cima del Alma: Sanación Integral 1 a 1 con David Montoya, Sanador Integral en Medellín y en línea. Vamos a la raíz de lo que cargas para que, por fin, puedas soltarlo.",
        "wa": "Hola David, vengo de tu página web y quiero pedir una primera cita.",
        "imagen": "img/sacsayhuaman.jpg",
        "cuerpo": _cuerpo("es"),
    },
    "en": {
        "url": "/en/",
        "menu": "Home",
        "titulo": "La Cima del Alma | David Montoya, Integral Healer in Medellín and online",
        "descripcion": "La Cima del Alma: one-to-one Integral Healing with David Montoya, Integral Healer in Medellín and online. We go to the root of what you carry so you can finally let it go.",
        "wa": "Hi David, I found your website and I'd like to book a first session.",
        "imagen": "img/sacsayhuaman.jpg",
        "cuerpo": _cuerpo("en"),
    },
}
