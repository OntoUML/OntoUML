# Configuration for the single-page OntoUML specification.
import os
import sys

sys.path.insert(0, os.path.abspath("."))

project = "OntoUML specification"
copyright = "OntoUML contributors"
author = "OntoUML contributors"
version = "1.0"
release = "1.0"

extensions = [
    "sphinx.ext.mathjax",
]
templates_path = ["_templates"]
source_suffix = ".rst"
master_doc = "index"
language = "en"
exclude_patterns = ["_build", ".venv", "Thumbs.db", ".DS_Store"]
pygments_style = "sphinx"

html_theme = "sphinx_rtd_theme"
html_logo = "_static/ontouml.png"
html_theme_options = {
    "collapse_navigation": False,
    "navigation_depth": 4,
}
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_show_copyright = False
html_title = "OntoUML specification"

htmlhelp_basename = "OntoUMLSpecification"


def setup(app):
    from ocl import OclLexer

    app.add_lexer("ocl", OclLexer)
