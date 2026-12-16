# -*- coding: utf-8 -*-
"""Página «clan» (español e inglés).

Pieza memorable: «la ronda», seis lugares de línea fina en círculo con el sello al centro y uno libre
para quien lee (los grupos son de 4 a 6 personas). CSS en src/extra/comunidad.css.
"""
from base import *  # noqa: F401,F403


def ronda(libre, etiqueta):
    """Seis lugares de línea fina alrededor del sello; el de abajo, frente a quien lee, está libre."""
    sillas = "".join(f'<li style="--i:{n}"></li>' for n in [0, 1, 2, 4, 5])
    return (f'<div class="ronda" role="img" aria-label="{etiqueta}"><ul aria-hidden="true">{sillas}'
            f'<li class="libre" style="--i:3"><span>{libre}</span></li></ul>'
            '<img src="{{A:img/sello.webp}}" alt="" width="600" height="600" loading="lazy"></div>')


# ----------------------------------------------------------------- CLAN
PAGINA = {
    "es": {
        "url": "/clan/",
        "menu": "Clan",
        "titulo": "Clases grupales y círculos de palabra · El Clan",
        "descripcion": "Clases grupales y círculos de palabra con David Montoya: de 4 a 6 personas, para sanar en grupo sin perderte. Entra a la lista de espera por WhatsApp.",
        "wa": "Hola David, vengo de la web (Clan) y quiero saber más del Clan.",
        "imagen": "img/grupo-peru.jpg",
        "wa_extra": {
            "WA_CLASES": ("Quiero un cupo en las clases", "Hola David, vengo de la web (Clan) y quiero entrar a la lista de espera de las clases grupales."),
            "WA_CIRCULOS": ("Quiero un cupo en los círculos", "Hola David, vengo de la web (Clan) y quiero entrar a la lista de espera de los círculos de palabra."),
        },
        "cuerpo": portada(
            "",
            "El Clan: sanar en grupo, sin perderte",
            "Si te interesa el misticismo, comprender la mecánica de tu energía, el conocimiento ancestral y conocerte de forma profunda y práctica, vas a amar estar en este Clan.",
            "grupo-peru", "David Montoya con cinco compañeros de viaje, abrazados frente a unas ruinas incas en Perú",
            acciones='{{WA}}<a class="enlace-flecha" href="#grupos">Ver los grupos</a>', posicion="center 62%")
        + """
<section class="f-claro">
  <div class="envoltura dos-col">
    """ + ronda("tú", "Seis lugares en círculo alrededor del sello de La Cima del Alma; uno está libre para ti") + """
    <div>
      <h2>Somos máximo seis, y uno de esos lugares es para ti.</h2>
      <p class="lead">En un grupo pequeño nadie se esconde: cada quien habla, y cada quien es escuchad@.</p>
    </div>
  </div>
</section>

<section class="f-salvia" id="grupos">
  <div class="envoltura">
    <div class="cabeza sola"><h2>Dos formas de estar en el Clan</h2></div>
    <div class="rejilla r2">
      <div class="tarjeta">
        <h3>Clases grupales</h3>
        <p>Aprendes el método y lo practicas con otr@s.</p>
        <ul class="lista-check">
          <li>1 o 2 clases por semana</li>
          <li>3 horas cada una</li>
          <li>De 4 a 6 personas</li>
        </ul>
        {{WA_CLASES}}
      </div>
      <div class="tarjeta">
        <h3>Círculos de palabra</h3>
        <p>Dices lo que sientes, te escuchan y descubres que no estás sol@.</p>
        <ul class="lista-check">
          <li>Grupos pequeños</li>
          <li>Sin juicios ni consejos no pedidos</li>
          <li>Fechas por anunciar</li>
        </ul>
        {{WA_CIRCULOS}}
      </div>
    </div>
  </div>
</section>

<section class="f-papel">
  <div class="envoltura dos-col">
    <figure class="foto-oficia"><img src="{{A:img/boda-oficia.webp}}" alt="David Montoya, de camisa blanca y con micrófono, oficiando una boda en la playa ante los invitados" width="1000" height="1333" loading="lazy"></figure>
    <div>
      <h2>Sostener a un grupo es mi oficio</h2>
      <p class="lead">En un círculo, en un salón o frente al mar: cuido el espacio para que cada quien pueda decir lo suyo.</p>
      <a class="enlace-flecha" href="{{URL:conoceme}}">Conoce mi historia</a>
    </div>
  </div>
</section>

<section class="f-menta">
  <div class="envoltura">
    <div class="cabeza sola"><h2>Cómo entras a la lista</h2></div>
    <ol class="pasos">
      <li><h3>Me escribes</h3><p>Por WhatsApp, y me dices si quieres clases, círculos o ambos.</p></li>
      <li><h3>Te anoto</h3><p>Quedas en la lista de espera, sin compromiso.</p></li>
      <li><h3>Te aviso</h3><p>Cuando abra un grupo, te escribo primero a ti con fechas y precio.</p></li>
    </ol>
  </div>
</section>
""" + cierre("¿Te guardo un lugar?", "Escríbeme y te anoto en la lista de espera.", "david-cuenco",
             "David Montoya meditando con un cuenco tibetano", posicion="center 25%"),
    },
    "en": {
        "url": "/en/clan/",
        "menu": "Clan",
        "titulo": "Group healing classes and talking circles · The Clan",
        "descripcion": "Group classes and talking circles with David Montoya: 4 to 6 people, to heal together without getting lost. Join the waiting list on WhatsApp.",
        "wa": "Hi David, I found your website (Clan) and I'd like to know more about the Clan.",
        "imagen": "img/grupo-peru.jpg",
        "wa_extra": {
            "WA_CLASES": ("Save me a spot in the classes", "Hi David, I found your website (Clan) and I'd like to join the waiting list for the group classes."),
            "WA_CIRCULOS": ("Save me a spot in the circles", "Hi David, I found your website (Clan) and I'd like to join the waiting list for the talking circles."),
        },
        "cuerpo": portada(
            "",
            "The Clan: heal in a group, without getting lost",
            "If you're drawn to mysticism, to understanding the mechanics of your energy, to ancestral knowledge and to knowing yourself in a deep and practical way, you'll love being in this Clan. Groups are held in Spanish.",
            "grupo-peru", "David Montoya with five travel companions, arm in arm in front of Inca ruins in Peru",
            acciones='{{WA}}<a class="enlace-flecha" href="#groups">See the groups</a>', posicion="center 62%")
        + """
<section class="f-claro">
  <div class="envoltura dos-col">
    """ + ronda("you", "Six places in a circle around the La Cima del Alma seal; one is free for you") + """
    <div>
      <h2>We are six at most, and one of those places is for you.</h2>
      <p class="lead">In a small group nobody hides: each person speaks, and each person is heard.</p>
    </div>
  </div>
</section>

<section class="f-salvia" id="groups">
  <div class="envoltura">
    <div class="cabeza sola"><h2>Two ways to be in the Clan</h2></div>
    <div class="rejilla r2">
      <div class="tarjeta">
        <h3>Group classes</h3>
        <p>You learn the method and practice it with others.</p>
        <ul class="lista-check">
          <li>1 or 2 classes a week</li>
          <li>3 hours each</li>
          <li>4 to 6 people</li>
        </ul>
        {{WA_CLASES}}
      </div>
      <div class="tarjeta">
        <h3>Talking circles</h3>
        <p>You say what you feel, you're heard, and you find out you're not alone.</p>
        <ul class="lista-check">
          <li>Small groups</li>
          <li>No judgment, no unasked-for advice</li>
          <li>Dates to be announced</li>
        </ul>
        {{WA_CIRCULOS}}
      </div>
    </div>
  </div>
</section>

<section class="f-papel">
  <div class="envoltura dos-col">
    <figure class="foto-oficia"><img src="{{A:img/boda-oficia.webp}}" alt="David Montoya, in a white shirt and holding a microphone, officiating a wedding on the beach before the guests" width="1000" height="1333" loading="lazy"></figure>
    <div>
      <h2>Holding a group is my craft</h2>
      <p class="lead">In a circle, in a room or by the sea: I take care of the space so everyone can say what's theirs.</p>
      <a class="enlace-flecha" href="{{URL:conoceme}}">Read my story</a>
    </div>
  </div>
</section>

<section class="f-menta">
  <div class="envoltura">
    <div class="cabeza sola"><h2>How to join the list</h2></div>
    <ol class="pasos">
      <li><h3>You message me</h3><p>On WhatsApp, and tell me if you want classes, circles or both.</p></li>
      <li><h3>I add you</h3><p>You're on the waiting list, with no commitment.</p></li>
      <li><h3>I let you know</h3><p>When a group opens, I write to you first with dates and price.</p></li>
    </ol>
  </div>
</section>
""" + cierre("Shall I save you a spot?", "Message me and I'll add you to the waiting list.", "david-cuenco",
             "David Montoya meditating with a Tibetan singing bowl", posicion="center 25%"),
    },
}
