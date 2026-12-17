#!/usr/bin/env python3
"""Genera el sitio estático de La Cima del Alma (español e inglés) en dist/.

Uso: python3 build.py [--base https://lacimadelalma.com]
Todo el texto vive en contenido.py; este archivo solo arma las páginas.
"""
import json
import re
import os
import posixpath
import shutil
import sys
from datetime import date
from urllib.parse import quote

from contenido import PAGINAS, COMUN, WA_NUMERO, REDES, INSTAGRAM, HOTMART

RAIZ = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(RAIZ, "src")
DIST = os.path.join(RAIZ, "dist")
BASE = "https://lacimadelalma.com"
if "--base" in sys.argv:
    BASE = sys.argv[sys.argv.index("--base") + 1].rstrip("/")

ICONO_WA = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91A9.85 9.85 0 0 0 12.04 2Zm0 18.15h-.01a8.23 8.23 0 0 1-4.2-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.23 8.25-8.23a8.2 8.2 0 0 1 8.23 8.24c0 4.54-3.7 8.23-8.22 8.23Zm4.52-6.16c-.25-.12-1.47-.72-1.7-.8-.23-.09-.39-.13-.56.12-.16.25-.64.8-.79.97-.14.16-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.12-.15.16-.25.25-.41.08-.17.04-.31-.02-.43-.06-.13-.56-1.35-.77-1.85-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.23.25-.87.85-.87 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.24 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.17-.47-.29Z"/></svg>'
)


SEARCH = '\n<meta name="claude:search" content="Vista previa del sitio web de La Cima del Alma, en español e inglés: Sanación Integral, espacios, empresas, Clan, podcast, Conóceme y contacto, con botones para escribir por WhatsApp. Diseño sobrio: fondo hueso, texto tinta, un solo verde azulado y franjas oscuras, títulos en Bodoni Moda, fotos grandes de David y de los Andes, botones en pastilla con ícono, testimonios con foto deslizables y logos de empresas en una rejilla.">'


def wa(mensaje):
    return f"https://wa.me/{WA_NUMERO}?text={quote(mensaje)}"


def boton_wa(texto, mensaje, clase="boton"):
    return f'<a class="{clase}" href="{wa(mensaje)}" target="_blank" rel="noopener"><span>{texto}</span><span class="ic">{ICONO_WA}</span></a>'


def ruta_archivo(url):
    """'/en/about/' -> 'en/about/index.html'"""
    return url.strip("/") + ("/index.html" if url.strip("/") else "index.html")


ABSOLUTO = False
VISTA_PREVIA = "--vista-previa" in sys.argv
if VISTA_PREVIA:
    DIST = os.path.join(RAIZ, "dist-vista-previa")
if "--salida" in sys.argv:  # para que varias personas construyan a la vez sin pisarse
    DIST = os.path.abspath(sys.argv[sys.argv.index("--salida") + 1])


def rel(desde, hacia):
    """Enlace relativo entre dos URLs del sitio (funciona en la vista previa y en el dominio)."""
    if ABSOLUTO:
        return hacia if hacia.startswith("/") else "/" + hacia
    origen = posixpath.dirname(ruta_archivo(desde))
    destino = ruta_archivo(hacia) if hacia.endswith("/") else hacia.lstrip("/")
    r = posixpath.relpath(destino, origen or ".")
    if r.endswith("index.html") and not VISTA_PREVIA:
        r = r[: -len("index.html")] or "./"
    return r


def activo(clave, actual):
    return ' aria-current="page"' if clave == actual else ""


def armar(clave, idioma):
    p = PAGINAS[clave][idioma]
    c = COMUN[idioma]
    url = p["url"]
    otro = "en" if idioma == "es" else "es"
    url_otro = PAGINAS[clave][otro]["url"]
    R = lambda destino: rel(url, destino)  # noqa: E731
    A = lambda nombre: rel(url, "/" + nombre)  # noqa: E731  (archivos estáticos)

    menu = "".join(
        f'<a href="{R(PAGINAS[k][idioma]["url"])}"{activo(k, clave)}>{PAGINAS[k][idioma]["menu"]}</a>'
        for k in c["orden_menu"]
    )
    cuerpo = p["cuerpo"]
    # marcadores dentro del contenido
    cuerpo = cuerpo.replace("{{WA}}", boton_wa(c["cta"], p["wa"]))
    cuerpo = cuerpo.replace("{{WA_BLANCO}}", boton_wa(c["cta"], p["wa"], "boton blanco"))
    for extra_clave, (texto, msj) in p.get("wa_extra", {}).items():
        cuerpo = cuerpo.replace("{{" + extra_clave + "}}", boton_wa(texto, msj))
    cuerpo = re.sub(r"\{\{A:([^}]+)\}\}", lambda m: A(m.group(1)), cuerpo)
    for k in PAGINAS:
        cuerpo = cuerpo.replace("{{URL:" + k + "}}", R(PAGINAS[k][idioma]["url"]))

    pie_links = "".join(
        f'<li><a href="{R(PAGINAS[k][idioma]["url"])}">{PAGINAS[k][idioma]["menu"]}</a></li>'
        for k in ["inicio"] + c["orden_menu"]
    )
    redes = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in REDES)

    url_abs = BASE + url
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "LocalBusiness",
                "@id": BASE + "/#negocio",
                "name": "La Cima del Alma",
                "url": BASE + "/",
                "image": BASE + "/img/logo-completo.png",
                "logo": BASE + "/img/simbolo-teal.png",
                "description": c["descripcion_negocio"],
                "disambiguatingDescription": "La Cima del Alma (lacimadelalma.com) es el espacio de Sanación Integral de David Montoya en Medellín y en línea. No es una clínica ni un servicio de psicología.",
                "telephone": "+" + WA_NUMERO,
                "priceRange": "$$",
                "address": {"@type": "PostalAddress", "addressLocality": "Medellín", "addressCountry": "CO"},
                "areaServed": ["Medellín", "Colombia", "Online"],
                "founder": {"@id": BASE + "/#david"},
                "sameAs": [u for _, u in REDES],
            },
            {
                "@type": "Person",
                "@id": BASE + "/#david",
                "name": "David Montoya",
                "jobTitle": c["titulo_david"],
                "worksFor": {"@id": BASE + "/#negocio"},
            },
        ],
    }
    jsonld["@graph"][0]["image"] = [BASE + "/img/david-cuenco.jpg", BASE + "/img/logo-completo.png"]
    jsonld["@graph"][1]["image"] = BASE + "/img/retrato.jpg"
    jsonld["@graph"][1]["sameAs"] = [INSTAGRAM, HOTMART]
    jsonld["@graph"].append({
        "@type": "WebSite", "@id": BASE + "/#sitio", "url": BASE + "/", "name": "La Cima del Alma",
        "alternateName": ["lacimadelalma", "La Cima del Alma, David Montoya"],
        "inLanguage": ["es", "en"], "publisher": {"@id": BASE + "/#negocio"},
    })
    if clave != "inicio":
        jsonld["@graph"].append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": c["inicio"], "item": BASE + PAGINAS["inicio"][idioma]["url"]},
                {"@type": "ListItem", "position": 2, "name": p["menu"], "item": url_abs},
            ],
        })
    if p.get("jsonld_extra"):
        jsonld["@graph"].append(p["jsonld_extra"])
    if p.get("faq"):
        jsonld["@graph"].append({
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]],
        })
    imagen = "img/og/" + os.path.basename(p["imagen"]) if p.get("imagen") else "img/og.jpg"
    hero = re.search(r'<section class="portada[^"]*">\s*<div class="envoltura">\s*<div class="foto"><img src="([^"]+)"', cuerpo)
    precarga = f'\n<link rel="preload" as="image" href="{hero.group(1)}" fetchpriority="high">' if hero else ""

    return f"""<!DOCTYPE html>
<html lang="{idioma}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.className="js"</script>
<title>{p["titulo"]}</title>
<meta name="description" content="{p["descripcion"]}">{SEARCH if VISTA_PREVIA else ""}
<link rel="canonical" href="{url_abs}">
<link rel="alternate" hreflang="es" href="{BASE + PAGINAS[clave]["es"]["url"]}">
<link rel="alternate" hreflang="en" href="{BASE + PAGINAS[clave]["en"]["url"]}">
<link rel="alternate" hreflang="x-default" href="{BASE + PAGINAS[clave]["es"]["url"]}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="La Cima del Alma">
<meta property="og:title" content="{p["titulo"]}">
<meta property="og:description" content="{p["descripcion"]}">
<meta property="og:url" content="{url_abs}">
<meta property="og:image" content="{BASE}/{imagen}">
<meta property="og:image:alt" content="{p["titulo"]}">
<meta name="twitter:image" content="{BASE}/{imagen}">
<meta name="author" content="David Montoya">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:locale" content="{"es_CO" if idioma == "es" else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5f2ec">
<link rel="icon" type="image/png" href="{A("favicon.png")}">
<link rel="apple-touch-icon" href="{A("img/apple-touch-icon.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,400&family=Source+Sans+3:ital,wght@0,400;0,600;1,400&display=swap">{precarga}
<link rel="stylesheet" href="{A("estilo.css")}">
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body>
<a class="saltar" href="#contenido">{c["saltar"]}</a>
<header class="encabezado">
  <div class="envoltura">
    <a class="marca" href="{R(PAGINAS["inicio"][idioma]["url"])}" aria-label="La Cima del Alma, {c["inicio"]}">
      <img src="{A("img/simbolo-teal.webp")}" alt="" width="40" height="40"><span>La Cima del Alma</span>
    </a>
    <button class="menu-boton" aria-expanded="false" aria-controls="menu">{c["menu"]}</button>
    <nav class="menu" id="menu" aria-label="{c["menu"]}">
      {menu}
      <a class="idioma" href="{R(url_otro)}" hreflang="{otro}" lang="{otro}">{c["otro_idioma"]}</a>
      {boton_wa(c["cta_corto"], p["wa"], "boton chico")}
    </nav>
  </div>
</header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie">
  <div class="envoltura">
    <div class="rejilla">
      <div>
        <img src="{A("img/simbolo-teal.webp")}" alt="" width="48" height="48">
        <p><strong>La Cima del Alma</strong><br>{c["pie_lema"]}</p>
        <p>{c["pie_lugar"]}</p>
      </div>
      <div><h3>{c["pie_paginas"]}</h3><ul>{pie_links}</ul></div>
      <div><h3>{c["pie_redes"]}</h3><ul>{redes}</ul></div>
    </div>
    <div class="aviso-pie">
      <span>{c["aviso"]}</span>
      <span>© {date.today().year} La Cima del Alma · <a href="https://legal.lacimadelalma.com/">{c["legal"]}</a></span>
    </div>
  </div>
</footer>
<a class="wa-flotante" href="{wa(p["wa"])}" target="_blank" rel="noopener" aria-label="{c["cta"]}">{ICONO_WA}</a>
<script>
  (function () {{
    var b = document.querySelector('.menu-boton'), m = document.getElementById('menu');
    var w = document.querySelector('.wa-flotante');
    if (w) {{
      var f = function () {{ w.classList.toggle('ver', window.scrollY > window.innerHeight * 0.75); }};
      window.addEventListener('scroll', f, {{ passive: true }}); f();
    }}
    if (!b) return;
    b.addEventListener('click', function () {{
      var abierto = m.classList.toggle('abierto');
      b.setAttribute('aria-expanded', abierto ? 'true' : 'false');
    }});
  }})();
</script>
</body>
</html>
"""


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(SRC, DIST, ignore=shutil.ignore_patterns("extra"))
    # estilo.css = sistema base + piezas extra de cada página (src/extra/*.css), en un solo archivo
    extra_dir = os.path.join(SRC, "extra")
    if os.path.isdir(extra_dir):
        with open(os.path.join(DIST, "estilo.css"), "a", encoding="utf-8") as f:
            for nombre in sorted(os.listdir(extra_dir)):
                if nombre.endswith(".css"):
                    f.write(f"\n/* ---- extra/{nombre} ---- */\n" + open(os.path.join(extra_dir, nombre), encoding="utf-8").read())
    urls = []
    for clave in PAGINAS:
        for idioma in ("es", "en"):
            url = PAGINAS[clave][idioma]["url"]
            destino = os.path.join(DIST, ruta_archivo(url))
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            with open(destino, "w", encoding="utf-8") as f:
                f.write(armar(clave, idioma))
            urls.append((clave, idioma, url))
    # sitemap con hreflang
    filas = []
    for clave, idioma, url in urls:
        alt = "".join(
            f'<xhtml:link rel="alternate" hreflang="{i}" href="{BASE + PAGINAS[clave][i]["url"]}"/>' for i in ("es", "en")
        )
        filas.append(f"<url><loc>{BASE + url}</loc>{alt}<lastmod>{date.today().isoformat()}</lastmod></url>")
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                'xmlns:xhtml="http://www.w3.org/1999/xhtml">' + "".join(filas) + "</urlset>\n")
    with open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    with open(os.path.join(DIST, "CNAME"), "w") as f:
        f.write("lacimadelalma.com\n")
    # 404 con enlaces absolutos (se sirve desde cualquier ruta)
    global ABSOLUTO
    ABSOLUTO = True
    for idioma, (t, l) in {"es": ("Esta página no existe", "Puede que la dirección haya cambiado con la web nueva. Empieza por el inicio o escríbeme por WhatsApp."),
                           "en": ("This page doesn't exist", "The address may have changed with the new website. Start from the home page or message me on WhatsApp.")}.items():
        html = armar("inicio", idioma)
        i0 = html.index('<main id="contenido">') + len('<main id="contenido">')
        i1 = html.index("</main>")
        html = html[:i0] + f'<section><div class="envoltura estrecho centro"><h1>{t}</h1><p class="lead">{l}</p><p><a class="boton" href="{PAGINAS["inicio"][idioma]["url"]}">{COMUN[idioma]["inicio"]}</a></p></div></section>' + html[i1:]
        html = html.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
        nombre = "404.html" if idioma == "es" else "en/404.html"
        with open(os.path.join(DIST, nombre), "w", encoding="utf-8") as f:
            f.write(html)
    ABSOLUTO = False
    print(f"Listo: {len(urls)} páginas en {DIST}")


if __name__ == "__main__":
    main()
