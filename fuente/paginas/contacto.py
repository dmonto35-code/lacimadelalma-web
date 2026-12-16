# -*- coding: utf-8 -*-
"""Página «contacto» (español e inglés).

Pieza memorable: el número de WhatsApp en grande, en letra de título, como un enlace.
Portada con el retrato de estudio (encuadre alto para no cortar la cabeza).
"""
from base import *  # noqa: F401,F403

_SITIO = "https://lacimadelalma.com"
_NUMERO = "+57 333 236 6073"


def _cuerpo(t):
    return portada("", t["h1"], t["lead"], "retrato", t["alt_portada"], clase="salvia", posicion="center 12%") + f"""
<section class="f-menta">
  <div class="envoltura">
    <h2 class="sobre-numero">{t["h2_numero"]}</h2>
    <a class="numero" href="https://wa.me/{WA_NUMERO}" target="_blank" rel="noopener" aria-label="{t["aria_numero"]}">{_NUMERO}</a>
    <p class="lead">{t["bajo_numero"]}</p>
  </div>
</section>

<section class="f-claro">
  <div class="envoltura">
    <div class="rejilla r3">
      <div class="tarjeta"><h3>{t["donde"]}</h3><p>{t["donde_txt"]}</p></div>
      <div class="tarjeta"><h3>{t["cita"]}</h3><p>{t["cita_txt"]}</p><a class="enlace-flecha" href="{{{{URL:sanacion}}}}">{t["cita_link"]}</a></div>
      <div class="tarjeta"><h3>Instagram</h3><p>{t["ig_txt"]}</p><a class="enlace-flecha" href="{INSTAGRAM}" target="_blank" rel="noopener">@lacimadelalma</a></div>
    </div>
    <p class="aviso">{t["aviso"]}</p>
  </div>
</section>
"""


_ES = {
    "h1": "Contacto: escríbeme por WhatsApp",
    "lead": "Cuéntame qué te está pasando y vemos juntos por dónde empezar.",
    "h2_numero": "Mi WhatsApp",
    "aria_numero": "Escribir por WhatsApp al +57 333 236 6073",
    "bajo_numero": "No tienes que tenerlo claro para escribirme ;)",
    "donde": "Dónde", "donde_txt": "En Medellín, Colombia, o en línea desde cualquier país.",
    "cita": "Primera cita", "cita_txt": "1 hora · $258.000 COP, presencial o en línea.",
    "cita_link": "Cómo es la cita", "ig_txt": "Reflexiones y anuncios de grupos.",
    "alt_portada": "Retrato de David Montoya riendo, con camisa blanca de lino",
    "aviso": "No reemplaza tratamiento médico o psiquiátrico. Lo complementa.",
}
_EN = {
    "h1": "Contact: message me on WhatsApp",
    "lead": "Tell me what's going on and we'll see together where to begin. I'm happy to work in English.",
    "h2_numero": "My WhatsApp",
    "aria_numero": "Message +57 333 236 6073 on WhatsApp",
    "bajo_numero": "You don't need to have it all figured out to write to me ;)",
    "donde": "Where", "donde_txt": "In Medellín, Colombia, or online from any country.",
    "cita": "First session", "cita_txt": "1 hour · $258,000 COP, in person or online.",
    "cita_link": "What a session is like", "ig_txt": "Reflections and group announcements.",
    "alt_portada": "Portrait of David Montoya laughing, in a white linen shirt",
    "aviso": "It does not replace medical or psychiatric treatment. It complements it.",
}

_DESC_ES = "Escríbele a David Montoya por WhatsApp para agendar tu cita de Sanación Integral: 1 hora, en Medellín o en línea. Cuéntale qué te pasa y empiecen juntos."
_DESC_EN = "Message David Montoya on WhatsApp to book your Integral Healing session: one hour, in Medellín or online. Tell him what's going on and start together."


def _ld(url, descripcion, idioma):
    return {"@type": "ContactPage", "url": _SITIO + url, "description": descripcion, "inLanguage": idioma,
            "mainEntity": {"@id": _SITIO + "/#negocio"}}


# ----------------------------------------------------------------- CONTACTO
PAGINA = {
    "es": {
        "url": "/contacto/",
        "menu": "Contacto",
        "titulo": "Contacto y citas por WhatsApp · La Cima del Alma",
        "descripcion": _DESC_ES,
        "wa": "Hola David, vengo de la web (Contacto) y quiero hablar contigo.",
        "imagen": "img/retrato.jpg",
        "jsonld_extra": _ld("/contacto/", _DESC_ES, "es"),
        "cuerpo": _cuerpo(_ES),
    },
    "en": {
        "url": "/en/contact/",
        "menu": "Contact",
        "titulo": "Contact and bookings on WhatsApp · La Cima del Alma",
        "descripcion": _DESC_EN,
        "wa": "Hi David, I found your website (Contact) and I'd like to talk to you.",
        "imagen": "img/retrato.jpg",
        "jsonld_extra": _ld("/en/contact/", _DESC_EN, "en"),
        "cuerpo": _cuerpo(_EN),
    },
}
