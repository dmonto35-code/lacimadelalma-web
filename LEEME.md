# Web de La Cima del Alma (lacimadelalma.com)

Sitio estático, bilingüe (español e inglés), hecho en Python sin dependencias.

- `DISENO.md`: sistema de diseño (colores, letras, botones, fotos, reglas). Léelo antes de cambiar algo.
- `paginas/<pagina>.py`: textos y estructura de cada página, en español e inglés.
- `base.py`: piezas comunes (portada, cierre, índice de caminos, testimonios, logos, cifras...) y datos (WhatsApp, redes, testimonios). `ESPACIOS_SANADOS` agrega la cuarta cifra cuando se confirme.
- `src/estilo.css`: estilos base; `src/extra/*.css`: piezas propias de algunas páginas (se unen al construir).
- `python3 build.py --salida docs` genera el sitio publicado en `docs/` (GitHub Pages sirve esa carpeta en lacimadelalma.com). Después de cambiar algo, vuelve a construir y sube `docs/` junto con el código.
- `python3 build.py --vista-previa [--salida carpeta]` genera una vista previa privada.

Fotos: no usar fotos del matrimonio propio de David (las bodas que David oficia sí).
Letras: Bodoni Moda y Source Sans 3, de Google Fonts (licencia libre OFL). Cabrito Didone es comercial y no tiene licencia web: no subirla aquí.
