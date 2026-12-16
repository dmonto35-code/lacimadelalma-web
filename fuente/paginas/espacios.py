# -*- coding: utf-8 -*-
"""Página «espacios» (español e inglés).

v4 «Sobria»: portada (suculentas y cuarzo) → claro (cuándo sanar un espacio, frases grandes
+ foto en arco) → piedra (la visita, 3 pasos) → papel (testimonios + enlace a
Empresas) → cierre.
"""
from base import *  # noqa: F401,F403


_T = {
    "es": {
        "portada": ("Sanación de espacios",
                    "Los espacios tienen alma. Se afectan por lo que en ellos sucede y su energía, a su vez, nos modifica a nosotros.",
                    "Matera con suculentas y un cuarzo blanco en un interior de piedra"),
        "ancla": "visita", "ancla_txt": "Cómo es la visita",
        "cuando_h": "¿Cuándo sanar un espacio?",
        "frases": ["Para abrir un ciclo nuevo, honrándolo y ritualizándolo con contundencia: cuando llegas a una casa o terminas de remodelar.", "Cuando en casa ya no hay paz.",
                   "Si el inmueble no se vende ni se alquila.", "Antes de empezar un proyecto."],
        "cristal_alt": "Matera con suculentas y un cuarzo en un jardín, junto a un edificio",
        "visita_h": "Así es la visita",
        "pasos": [("Visita de 3 a 4 horas", "Leo la energía del espacio."),
                  ("Intervención", "Liberamos bloqueos y equilibramos."),
                  ("Antes y después", "Recibes el Cuadro Energético con un plan de acción.")],
                "empresa": "¿Es tu oficina o tu empresa?", "empresa_link": "Ver el trabajo con empresas",
        "testimonios_h": "Lo que cuentan quienes ya lo hicieron",
        "cierre": ("¿Qué espacio quieres sanar?", "Cuéntame por WhatsApp dónde queda y qué está pasando ahí.",
                   "Cristales y piedras sobre una mesa de sanación"),
    },
    "en": {
        "portada": ("Space healing",
                    "Spaces have a soul. They are affected by what happens in them, and their energy, in turn, changes us.",
                    "Planter with succulents and a white quartz crystal in a stone interior"),
        "ancla": "visit", "ancla_txt": "How the visit works",
        "cuando_h": "When should you heal a space?",
        "frases": ["To open a new cycle, honoring it and marking it with a powerful ritual: when you move into a home or finish a renovation.", "When there's no peace at home.",
                   "If the property won't sell or rent.", "Before a project begins."],
        "cristal_alt": "Planter with succulents and a quartz crystal in a garden, next to a building",
        "visita_h": "What the visit is like",
        "pasos": [("A 3 to 4-hour visit", "I read the energy of the space."),
                  ("Intervention", "We release blocks and rebalance."),
                  ("Before and after", "You get the Energy Chart with an action plan.")],
                "empresa": "Is it your office or your company?", "empresa_link": "See the work with companies",
        "testimonios_h": "What people who have done it say",
        "cierre": ("Which space would you like to heal?", "Tell me on WhatsApp where it is and what's going on there.",
                   "Crystals and stones on a healing table"),
    },
}


def _cuerpo(i):
    t = _T[i]
    h1, lead, alt = t["portada"]
    ch, cp, calt = t["cierre"]
    frases = "".join(f"<li>{x}</li>" for x in t["frases"])
    pasos = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["pasos"])
    return (portada(None, h1, lead, "suculenta-cuarzo", alt, posicion="center 62%",
                    acciones=f'{{{{WA}}}}<a class="enlace-flecha" href="#{t["ancla"]}">{t["ancla_txt"]}</a>')
            + f"""
<section class="f-claro">
  <div class="envoltura dos-col">
    <div>
      <h2>{t["cuando_h"]}</h2>
      <ul class="frases frases-una">{frases}</ul>
    </div>
    <div class="foto-marco"><img src="{{{{A:img/suculenta-jardin.webp}}}}" alt="{t["cristal_alt"]}" width="900" height="1200" loading="lazy"></div>
  </div>
</section>

<section id="{t["ancla"]}" class="f-menta">
  <div class="envoltura">
    <h2>{t["visita_h"]}</h2>
    <ol class="pasos">{pasos}</ol>
  </div>
</section>

<section class="f-papel">
  <div class="envoltura">
    <div class="cabeza sola"><h2>{t["testimonios_h"]}</h2></div>
    {testimonios(T_ESPACIOS, i)}
    <div class="puente"><p>{t["empresa"]}</p><a class="enlace-flecha" href="{{{{URL:empresas}}}}">{t["empresa_link"]}</a></div>
  </div>
</section>
""" + cierre(ch, cp, "cristales", calt, posicion="center 45%"))


PAGINA = {
    "es": {
        "url": "/espacios/",
        "menu": "Espacios",
        "titulo": "Sanación de espacios en Medellín | La Cima del Alma",
        "descripcion": "Sanación de espacios en Medellín: tu casa, oficina o lote guardan lo que pasa en ellos. Leo su energía, liberamos bloqueos y te dejo un plan de acción.",
        "wa": "Hola David, vengo de la web (Espacios) y quiero sanar un espacio.",
        "imagen": "img/suculenta-cuarzo.jpg",
        "cuerpo": _cuerpo("es"),
    },
    "en": {
        "url": "/en/spaces/",
        "menu": "Spaces",
        "titulo": "Space healing in Medellín | La Cima del Alma",
        "descripcion": "Space healing in Medellín: your home, office or land holds what happens in it. I read its energy, we release blocks and you get an action plan.",
        "wa": "Hi David, I found your website (Spaces) and I'd like to heal a space.",
        "imagen": "img/suculenta-cuarzo.jpg",
        "cuerpo": _cuerpo("en"),
    },
}
