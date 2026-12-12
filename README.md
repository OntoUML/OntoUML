# OntoUML specification

[![Documentation Status](https://readthedocs.org/projects/ontouml/badge/?version=latest)](https://ontouml.readthedocs.io/en/latest/?badge=latest)

Single-page specification of OntoUML, a UML profile for ontology-driven conceptual modeling.

The published site is [ontouml.readthedocs.io](https://ontouml.readthedocs.io).

## Build

Python 3.11 or newer. From this directory:

```sh
uv sync
uv run sphinx-build -b singlehtml . _build/singlehtml
```

Open `_build/singlehtml/index.html`.

## Repository layout

- `*.rst` is the specification text.
- `diagrams/` holds the figures.
- `tonto/models/` holds the Tonto models for those figures, with view files in `tonto/views/`.
