# -*- coding: utf-8 -*-
"""Arma PAGINAS desde paginas/<clave>.py. Los textos de cada página viven en su archivo;
las piezas comunes (testimonios, logos, portada...) en base.py."""
import importlib
from base import *  # noqa: F401,F403
from base import COMUN, WA_NUMERO, REDES, INSTAGRAM  # noqa: F401

ORDEN = ["inicio", "sanacion", "espacios", "empresas", "clan", "podcast", "conoceme", "contacto"]
PAGINAS = {k: importlib.import_module("paginas." + k).PAGINA for k in ORDEN}
