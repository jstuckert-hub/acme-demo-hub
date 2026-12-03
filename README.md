# Acme Persona Demo Hub

Fictitious Acme Corp internal pages, each with a Yoodli persona embedded, for demonstrating persona use cases.

- `index.html` is the published page (do not edit by hand).
- `content.py` holds all scenario content; `template.html` is the page shell.
- Run `python3 build.py` after editing either, then commit `index.html`.
- Paste each persona's Yoodli scenario ID into the `PERSONAS` object at the top of the script in `template.html`, rebuild, and push.

The benefits portal (the deep example) lives in its own repo: acme-benefits-demo.
