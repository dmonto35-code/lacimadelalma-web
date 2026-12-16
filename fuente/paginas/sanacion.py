# -*- coding: utf-8 -*-
"""Página «sanacion» (español e inglés).

v4 «Sobria»: portada (cristales, con precio junto al botón) → claro (retrato + 4 cuerpos)
→ foto ancha → piedra (proceso) → noche (para quién + precio) → papel (testimonios)
→ piedra (preguntas, en acordeón) → cierre. El CSS del acordeón vive en src/extra/servicios.css.
"""
from base import *  # noqa: F401,F403


# ----------------------------------------------------------------- SANACIÓN INTEGRAL
_FAQ_ES = [
    ("¿Qué es un Sanador Integral?", "Alguien que trabaja tus 4 cuerpos a la vez: físico, emocional, mental y energético. Uno lectura energética, terapia somática, resignificación y método para que no solo entiendas tu patrón: lo sueltes."),
    ("¿Cuánto cuesta la primera cita?", "La primera cita de 1 hora cuesta $258.000 COP, presencial en Medellín o en línea. Si decides seguir, la cita de construcción de tu plan es de obsequio."),
    ("¿Cuántas sesiones necesito?", "Los procesos son de 5, 7 o 9 sesiones, según tu plan."),
    ("¿Es normal sentirme peor después de una sesión?", "A veces sí. Es como cuando vas al gimnasio: al otro día el músculo duele porque está creciendo. Sanar es complejo, pero también es el proceso que te deja liberar el camino para que logres salir del punto donde estás y construir la vida que de verdad quieres. Date unos días y respira."),
    ("¿Reemplaza a mi médico o psiquiatra?", "No. La Sanación Integral no reemplaza tratamiento médico o psiquiátrico. Lo complementa."),
]
_FAQ_EN = [
    ("What is an Integral Healer?", "Someone who works with your 4 bodies at once: physical, emotional, mental and energetic. I combine energy reading, somatic therapy, reframing and method so you don't just understand your pattern: you release it."),
    ("How much is the first session?", "The first 1-hour session is COP 258,000, in person in Medellín or online. If you decide to continue, the session where we build your plan is a gift."),
    ("How many sessions will I need?", "Processes are 5, 7 or 9 sessions, depending on your plan."),
    ("Is it normal to feel worse after a session?", "Sometimes, yes. It's like going to the gym: the next day your muscle hurts because it's growing. Healing is complex, but it's also the process that clears the way so you can get out of where you are and build the life you truly want. Give yourself a few days and breathe."),
    ("Does it replace my doctor or psychiatrist?", "No. Integral Healing does not replace medical or psychiatric treatment. It complements it."),
]


def faq_html(lista):
    """Acordeón accesible: <details>/<summary> nativo (teclado y lector de pantalla sin JS)."""
    return '<div class="acordeon">' + "".join(
        f'<details{" open" if n == 0 else ""}><summary><h3>{q}</h3></summary><p>{a}</p></details>'
        for n, (q, a) in enumerate(lista)
    ) + "</div>"


_T = {
    "es": {
        "portada": ("Sanación Integral para ir a la raíz",
                    "Integramos tus heridas para transformar el veneno que te habita en la medicina que te empodera. Un contenedor seguro, de amor incondicional y sin juicios, en Medellín o en línea.",
                    "Manos de David Montoya, Sanador Integral, ordenando cristales para una sesión"),
        "ancla": "proceso", "ancla_txt": "Así es el proceso",
        "dato": "<strong>Primera cita de 1 hora: $258.000.</strong> Si sigues, la cita de tu plan es de obsequio.",
        "retrato_alt": "Retrato de David Montoya riendo, con camisa blanca",
        "cuerpos_h": "Tus 4 cuerpos, a la vez",
        "cuerpos_p": "Trabajo con lectura energética, terapia somática, resignificación, reiki, cristales y sonido, y a veces con lo que traes de otras vidas. Te guío para que tú tengas la autoridad sobre tu vida.",
        "foto_alt": "Manos de David sosteniendo un cuenco tibetano durante una sesión",
        "proceso_h": "Así es el proceso",
        "camino_h": "El camino tiene un orden",
        "camino_lead": "Nadie sube al mismo ritmo. Empiezas en el escalón donde estás hoy, y a veces toca volver a uno anterior, y está bien.",
        "pasos": [("Conversación consciente", "Fijamos tu intención."),
                  ("Lectura energética", "Chakras, aura y cuerpos sutiles."),
                  ("Tu plan, de obsequio", "Lo diseñamos juntos."),
                  ("5, 7 o 9 sesiones", "Si comenzamos un proceso, estoy ahí disponible si me escribes entre citas.")],
        "para_h": "Para personas sensibles que ya decidieron dejar de repetir el patrón que les genera sufrimiento",
        "para": ["Tu pareja o tu familia te duelen.", "El trabajo o la ansiedad te desbordan.",
                 "Tu cuerpo te está hablando.", "Quieres cuidar el bienestar que ya construiste."],
        "precio_h": "Primera cita de 1 hora",
        "valor": "$258.000", "valor_n": "COP, en Medellín o en línea",
        "precio_p": "Lectura energética y hoja de ruta. Si sigues, la cita de construcción de tu plan es de obsequio.",
        "testimonios_h": "Quienes ya vinieron",
        "faq_h": "Lo que más me preguntan",
        "cierre": ("¿Empezamos?", "Escríbeme por WhatsApp y buscamos la hora de tu primera cita.",
                   "David Montoya sonriendo con los ojos cerrados"),
    },
    "en": {
        "portada": ("Integral Healing to go to the root",
                    "We integrate your wounds to turn the poison that lives in you into the medicine that empowers you. A safe container of unconditional love, free of judgment, in Medellín or online, in English too.",
                    "Hands of David Montoya, Integral Healer, arranging crystals for a session"),
        "ancla": "process", "ancla_txt": "How the process works",
        "dato": "<strong>First 1-hour session: COP 258,000.</strong> If you continue, your plan session is a gift.",
        "retrato_alt": "Portrait of David Montoya laughing, in a white shirt",
        "cuerpos_h": "Your 4 bodies, at once",
        "cuerpos_p": "I work with energy reading, somatic therapy, reframing, reiki, crystals and sound, and sometimes with what you bring from other lives. I guide you so that you hold the authority over your life.",
        "foto_alt": "David's hands holding a Tibetan singing bowl during a session",
        "proceso_h": "How the process works",
        "camino_h": "The path has an order",
        "camino_lead": "Nobody climbs at the same pace. You start on the step where you are today, and sometimes you go back to an earlier one, and that's fine.",
        "pasos": [("A conscious conversation", "We set your intention."),
                  ("Energy reading", "Chakras, aura and subtle bodies."),
                  ("Your plan, as a gift", "We design it together."),
                  ("5, 7 or 9 sessions", "Once we start a process, I'm there for you if you message me between sessions.")],
        "para_h": "For sensitive people who have decided to stop repeating the pattern that makes them suffer",
        "para": ["Your partner or family hurt.", "Work or anxiety overwhelm you.",
                 "Your body is talking to you.", "You want to care for the wellbeing you've built."],
        "precio_h": "First 1-hour session",
        "valor": "COP 258,000", "valor_n": "In Medellín or online",
        "precio_p": "Energy reading and roadmap. If you continue, the session where we build your plan is a gift.",
        "testimonios_h": "People who have come before",
        "faq_h": "What people ask me most",
        "cierre": ("Shall we begin?", "Message me on WhatsApp and we'll find a time for your first session.",
                   "David Montoya smiling with his eyes closed"),
    },
}


def _cuerpo(i):
    t = _T[i]
    faq = _FAQ_ES if i == "es" else _FAQ_EN
    pasos = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["pasos"])
    para = "".join(f"<li>{x}</li>" for x in t["para"])
    h1, lead, alt = t["portada"]
    ch, cp, calt = t["cierre"]
    return (portada(None, h1, lead, "cristales", alt, posicion="center 40%",
                    acciones=f'{{{{WA}}}}<a class="enlace-flecha" href="#{t["ancla"]}">{t["ancla_txt"]}</a>',
                    extra=f'<p class="dato-cita">{t["dato"]}</p>')
            + f"""
<section class="f-claro">
  <div class="envoltura dos-col">
    <figure class="retrato"><img src="{{{{A:img/retrato.webp}}}}" alt="{t["retrato_alt"]}" width="900" height="1444" loading="lazy"></figure>
    <div>
      <h2>{t["cuerpos_h"]}</h2>
      <p class="lead">{t["cuerpos_p"]}</p>
      {cuerpos(i)}
    </div>
  </div>
</section>
""" + foto_ancha("manos-cuenco", t["foto_alt"], "center 38%") + f"""
<section id="{t["ancla"]}" class="f-menta">
  <div class="envoltura">
    <h2>{t["proceso_h"]}</h2>
    <ol class="pasos cuatro">{pasos}</ol>
  </div>
</section>

<section class="f-claro">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["camino_h"]}</h2><p class="lead">{t["camino_lead"]}</p></div>
    {camino(i, con_texto=True)}
  </div>
</section>

<section class="f-durazno">
  <div class="envoltura dos-col">
    <div>
      <h2>{t["para_h"]}</h2>
      <ul class="lista-check">{para}</ul>
    </div>
    <div class="precio">
      <h3>{t["precio_h"]}</h3>
      <p class="valor">{t["valor"]}<small>{t["valor_n"]}</small></p>
      <p>{t["precio_p"]}</p>
      {{{{WA}}}}
      <p class="aviso">{COMUN[i]["aviso"]}</p>
    </div>
  </div>
</section>

<section class="f-papel">
  <div class="envoltura">
    <div class="cabeza sola"><h2>{t["testimonios_h"]}</h2></div>
    {testimonios(T_PERSONAS, i, 6)}
  </div>
</section>

<section class="f-menta">
  <div class="envoltura dos-col arriba">
    <h2>{t["faq_h"]}</h2>
    {faq_html(faq)}
  </div>
</section>
""" + cierre(ch, cp, "david-sonrisa", calt, posicion="center 25%"))


PAGINA = {
    "es": {
        "url": "/sanacion-integral/",
        "menu": "Sanación Integral",
        "titulo": "Sanación Integral 1 a 1 en Medellín y en línea",
        "descripcion": "Sanación Integral 1 a 1 con David Montoya, en Medellín o en línea: lectura energética, plan de obsequio y acompañamiento. Primera cita: $258.000.",
        "wa": "Hola David, vengo de la web (Sanación Integral) y quiero agendar mi primera cita.",
        "imagen": "img/cristales.jpg",
        "faq": _FAQ_ES,
        "jsonld_extra": {
            "@type": "Service",
            "name": "Sanación Integral 1 a 1",
            "provider": {"@id": "https://lacimadelalma.com/#negocio"},
            "areaServed": ["Medellín", "Online"],
            "offers": {"@type": "Offer", "name": "Primera cita de 1 hora", "price": "258000", "priceCurrency": "COP"},
        },
        "cuerpo": _cuerpo("es"),
    },
    "en": {
        "url": "/en/integral-healing/",
        "menu": "Integral Healing",
        "titulo": "Integral Healing sessions in Medellín and online",
        "descripcion": "One-to-one Integral Healing with David Montoya, in Medellín or online: energy reading, a personal plan and close support. First session: COP 258,000.",
        "wa": "Hi David, I found your website (Integral Healing) and I'd like to book my first session.",
        "imagen": "img/cristales.jpg",
        "faq": _FAQ_EN,
        "jsonld_extra": {
            "@type": "Service",
            "name": "One-to-one Integral Healing",
            "provider": {"@id": "https://lacimadelalma.com/#negocio"},
            "areaServed": ["Medellín", "Online"],
            "offers": {"@type": "Offer", "name": "First 1-hour session", "price": "258000", "priceCurrency": "COP"},
        },
        "cuerpo": _cuerpo("en"),
    },
}
