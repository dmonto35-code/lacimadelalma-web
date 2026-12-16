# -*- coding: utf-8 -*-
"""Página «empresas» (español e inglés).

v4 «Sobria»: portada (velas) → cifras → papel (logos: la pieza fuerte) → foto ancha
(cristales) → piedra (tres formas de trabajar + enlace a Espacios) → cierre.
"""
from base import *  # noqa: F401,F403


_T = {
    "es": {
        "portada": ("Las empresas también tienen energía, y se lee",
                    "Desde 2018 acompaño equipos con lectura energética, sesiones y talleres. Más de 50 empresas ya lo vivieron.",
                    "Velas encendidas en penumbra, cada una con una intención escrita"),
        "ancla": "formas", "ancla_txt": "Tres formas de trabajar",
        "logos_h": "Han confiado en mí",
        "foto_alt": "Manos de David ordenando cristales sobre una mesa gris",
        "oficina": "¿Quieres sanar la energía de tu oficina?", "oficina_link": "Sanación de espacios",
        "formas_h": "Cómo trabajo con empresas",
        "formas": [("Consultoría con Cuadro Energético", "Leo la energía de tu empresa y te dejo un plan de acción."),
                   ("Sesiones para el equipo", "Sesiones individuales y ciclos de sostenimiento."),
                   ("Talleres y charlas", "Emociones, energía y bienestar, en grupo.")],
        "cierre": ("Empecemos con una consulta previa", "Una conversación para ver qué necesita tu equipo y si soy la persona indicada.",
                   "David Montoya con un cuenco tibetano"),
    },
    "en": {
        "portada": ("Companies have energy too, and it can be read",
                    "Since 2018 I've supported teams with energy readings, sessions and workshops. More than 50 companies have lived it.",
                    "Lit candles in the dark, each with a written intention"),
        "ancla": "ways", "ancla_txt": "Three ways to work together",
        "logos_h": "They have trusted me",
        "foto_alt": "David's hands arranging crystals on a grey table",
        "oficina": "Want to heal the energy of your office?", "oficina_link": "Space healing",
        "formas_h": "How I work with companies",
        "formas": [("Consulting with an Energy Chart", "I read your company's energy and leave you an action plan."),
                   ("Sessions for the team", "Individual sessions and ongoing support cycles."),
                   ("Workshops and talks", "Emotions, energy and wellbeing, as a group.")],
        "cierre": ("Let's start with an initial consultation", "A conversation to see what your team needs and whether I'm the right person.",
                   "David Montoya with a Tibetan singing bowl"),
    },
}


def _cuerpo(i):
    t = _T[i]
    h1, lead, alt = t["portada"]
    ch, cp, calt = t["cierre"]
    formas = "".join(f'<div class="tarjeta"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["formas"])
    return (portada(None, h1, lead, "velas", alt, posicion="center 55%",
                    acciones=f'{{{{WA}}}}<a class="enlace-flecha" href="#{t["ancla"]}">{t["ancla_txt"]}</a>')
            + cifras(i)
            + f"""
<section class="f-papel">
  <div class="envoltura">
    <div class="cabeza sola"><h2>{t["logos_h"]}</h2></div>
    {logos()}
  </div>
</section>
""" + foto_ancha("cristales", t["foto_alt"], "center 45%") + f"""
<section id="{t["ancla"]}" class="f-menta">
  <div class="envoltura">
    <h2>{t["formas_h"]}</h2>
    <div class="rejilla r3">{formas}</div>
    <div class="puente"><p>{t["oficina"]}</p><a class="enlace-flecha" href="{{{{URL:espacios}}}}">{t["oficina_link"]}</a></div>
  </div>
</section>
""" + cierre(ch, cp, "david-cuenco", calt, posicion="center 25%"))


PAGINA = {
    "es": {
        "url": "/empresas/",
        "menu": "Empresas",
        "titulo": "Consultoría holística para empresas | La Cima del Alma",
        "descripcion": "Consultoría holística para empresas en Medellín: lectura energética con Cuadro Energético, sesiones para el equipo y talleres. Más de 50 empresas.",
        "wa": "Hola David, vengo de la web (Empresas) y quiero una consulta previa para mi empresa.",
        "imagen": "img/velas.jpg",
        "cuerpo": _cuerpo("es"),
    },
    "en": {
        "url": "/en/companies/",
        "menu": "Companies",
        "titulo": "Holistic consulting for companies | La Cima del Alma",
        "descripcion": "Holistic consulting for companies in Medellín: energy readings with an Energy Chart, team sessions and workshops. Over 50 companies supported.",
        "wa": "Hi David, I found your website (Companies) and I'd like an initial consultation for my company.",
        "imagen": "img/velas.jpg",
        "cuerpo": _cuerpo("en"),
    },
}
