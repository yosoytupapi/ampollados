# Ampollados

Resultados del remo argentino: regatas oficiales, promocionales, travesías y el seleccionado.

Sitio: https://ampollados.com.ar

- `public/index.html`: la página completa.
- `public/data/*.json`: una regata por archivo; `public/data/index.json` lista las regatas y los clubes.
- `public/data/alias.json`: unificación de nombres de remeros (variantes → nombre que se muestra).

Para sumar resultados se agrega el JSON de la regata en `public/data/`, se suma su id en `public/data/index.json` y se sube el cambio: Cloudflare publica la página sola.

Cada cambio en la rama `main` se publica solo en Cloudflare.

## Direcciones y Google

Cada remero, club y regata tiene su dirección (`/remeros/<id>`, `/clubes/<id>`, `/regatas/<id>`). `worker.js` les pone título y descripción propios, tomados de `public/meta.json`.

Después de cambiar datos, correr `python3 scripts/build_meta.py` para regenerar `meta.json` y `sitemap.xml`.
