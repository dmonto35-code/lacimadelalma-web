# -*- coding: utf-8 -*-
"""Página «podcast» (español e inglés).

Pieza memorable: el episodio en grande sobre lámina grafito, como una pantalla.
El nombre «Tu Punto Medio» está sin confirmar: se mantiene como está.
"""
from base import *  # noqa: F401,F403

_SITIO = "https://lacimadelalma.com"


def _serie(url, descripcion, idioma):
    return {
        "@type": "PodcastSeries",
        "name": "Tu Punto Medio",
        "url": _SITIO + url,
        "description": descripcion,
        "inLanguage": "es",
        "author": {"@id": _SITIO + "/#david"},
        "image": _SITIO + "/img/ep2-obsesiones.jpg",
        "sameAs": [EP2_YT, EP2_SP],
        "hasPart": {
            "@type": "PodcastEpisode",
            "name": "Obsesiones: ¿por qué no soy disciplinado con mis sueños?",
            "url": EP2_YT,
            "associatedMedia": {"@type": "MediaObject", "contentUrl": EP2_SP},
        },
    }


def _episodio(ancla, alt, ante, titulo, invitado, yt, sp):
    return f"""
<section class="f-grafito" id="{ancla}">
  <div class="envoltura">
    <a class="pantalla" href="{EP2_YT}" target="_blank" rel="noopener"><img src="{{{{A:img/ep2-obsesiones.webp}}}}" alt="{alt}" width="1280" height="720" loading="lazy"></a>
    <div class="episodio-texto">
      <span class="antetitulo">{ante}</span>
      <h2>{titulo}</h2>
      <p class="lead">{invitado}</p>
      <div class="plataformas"><a class="enlace-flecha" href="{EP2_YT}" target="_blank" rel="noopener">{yt}</a><a class="enlace-flecha" href="{EP2_SP}" target="_blank" rel="noopener">{sp}</a></div>
    </div>
  </div>
</section>
"""


def _cursos(titulo, texto, boton, alt):
    return f"""
<section class="f-claro">
  <div class="envoltura dos-col">
    <div>
      <h2>{titulo}</h2>
      <p class="lead">{texto}</p>
      <a class="enlace-flecha" href="{HOTMART}" target="_blank" rel="noopener">{boton}</a>
    </div>
    <div class="foto-marco"><img src="{{{{A:img/cristales.webp}}}}" alt="{alt}" width="900" height="1127" loading="lazy"></div>
  </div>
</section>
"""


_DESC_ES = "Tu Punto Medio, el podcast de David Montoya sobre emociones, energía y el camino del medio. Escúchalo en YouTube o Spotify y sigue con sus cursos en línea."
_DESC_EN = "Tu Punto Medio, David Montoya's podcast on emotions, energy and the middle path (in Spanish). Watch on YouTube or listen on Spotify, then try his courses."

# ----------------------------------------------------------------- PODCAST
PAGINA = {
    "es": {
        "url": "/podcast/",
        "menu": "Podcast",
        "titulo": "Podcast Tu Punto Medio: emociones y energía · David Montoya",
        "descripcion": _DESC_ES,
        "wa": "Hola David, vengo de la web (Podcast) y quiero pedir una cita.",
        "imagen": "img/ep2-obsesiones.jpg",
        "jsonld_extra": _serie("/podcast/", _DESC_ES, "es"),
        "cuerpo": portada(
            "",
            "Tu Punto Medio, el podcast",
            "SIEMPRE que entras en sufrimiento es porque te alejaste del punto medio. De eso hablamos aquí, con invitados y sin filtro.",
            "manos-cuenco", "Manos de David tocando un cuenco tibetano", clase="papel",
            acciones='<a class="enlace-flecha" href="#ultimo-episodio">Ver el último episodio</a>',
            posicion="center 45%")
        + _episodio("ultimo-episodio", "Miniatura del episodio Obsesiones del podcast Tu Punto Medio: David y Sebastián U. Chinkovsky frente a los micrófonos",
                    "Último episodio",
                    "Obsesiones: ¿por qué no soy disciplinado con mis sueños?",
                    "Con Sebastián U. Chinkovsky.", "Ver en YouTube", "Escuchar en Spotify")
        + _cursos("Cursos en línea, a tu ritmo",
                  "Mis cursos grabados están en Hotmart, ordenados por los escalones del método.",
                  "Ver los cursos en Hotmart", "Piedras y cristales de colores sobre una mesa, con las manos de David")
        + cierre("¿No sabes por dónde empezar?", "Escríbeme y te recomiendo una sola cosa.", "david-sonrisa",
                 "David Montoya sonriendo con los ojos cerrados", posicion="center 30%"),
    },
    "en": {
        "url": "/en/podcast/",
        "menu": "Podcast",
        "titulo": "Tu Punto Medio podcast: emotions and energy · David Montoya",
        "descripcion": _DESC_EN,
        "wa": "Hi David, I found your website (Podcast) and I'd like to book a session.",
        "imagen": "img/ep2-obsesiones.jpg",
        "jsonld_extra": _serie("/en/podcast/", _DESC_EN, "en"),
        "cuerpo": portada(
            "",
            "Tu Punto Medio, the podcast",
            "Whenever you fall into suffering, it's ALWAYS because you strayed from the middle point. That's what we talk about here, with guests and no filter. In Spanish.",
            "manos-cuenco", "David's hands playing a Tibetan singing bowl", clase="papel",
            acciones='<a class="enlace-flecha" href="#latest-episode">Watch the latest episode</a>',
            posicion="center 45%")
        + _episodio("latest-episode", "Thumbnail of the Obsessions episode of the Tu Punto Medio podcast: David and Sebastián U. Chinkovsky at the microphones",
                    "Latest episode",
                    "Obsessions: why am I not disciplined with my dreams?",
                    "With Sebastián U. Chinkovsky.", "Watch on YouTube", "Listen on Spotify")
        + _cursos("Online courses, at your own pace",
                  "My recorded courses are on Hotmart, ordered by the steps of the method. In Spanish.",
                  "See the courses on Hotmart", "Colorful stones and crystals on a table, with David's hands")
        + cierre("Not sure where to start?", "Message me and I'll recommend just one thing.", "david-sonrisa",
                 "David Montoya smiling with his eyes closed", posicion="center 30%"),
    },
}
