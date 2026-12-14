# Ampollados

Resultados del remo argentino: regatas oficiales, promocionales, travesías y el seleccionado.

Sitio: https://ampollados.com.ar

- `index.html`: la página completa.
- `data/*.json`: una regata por archivo; `data/index.json` lista las regatas y los clubes.
- `data/alias.json`: unificación de nombres de remeros (variantes → nombre que se muestra).

Para sumar resultados se agrega el JSON de la regata en `data/`, se suma su id en `data/index.json` y se sube el cambio: Cloudflare publica la página sola.
