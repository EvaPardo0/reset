# Reset

App personal en pruebas. Se abre desde GitHub Pages (carpeta `docs`).

## Dos idiomas
Sale en inglés por defecto. Se cambia en la portada o en 2027 > Settings (Personalizar). Quien ya la usaba en español la sigue viendo en español.

`docs/index.html` se genera; no se edita a mano. Lo que se edita está en `i18n/`:
- `app.es.js`: el programa, con los textos en español
- `data.en.js`: los contenidos en inglés (ámbitos, cartas, planes, metas, rutinas)
- `ui.txt`: los textos de pantalla, una línea por texto, `español⇒inglés`
- `python3 i18n/build.py`: monta los dos y avisa si algo se queda sin traducir
