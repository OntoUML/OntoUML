"""Pygments lexer for the OCL invariants in this specification."""

from pygments.lexer import RegexLexer, bygroups, words
from pygments.token import (
    Comment,
    Keyword,
    Name,
    Number,
    Operator,
    Punctuation,
    String,
    Whitespace,
)


class OclLexer(RegexLexer):
    """Highlight OntoUML's OCL invariants.

    Pygments has no OCL lexer. This one covers the forms used here:
    ``context`` and ``inv`` headings, ``let`` bindings, ``if`` expressions,
    collection calls, and enumeration literals such as ``OntologicalNature::TYPE``.
    """

    name = "OCL"
    aliases = ["ocl"]
    filenames = ["*.ocl"]
    mimetypes = ["text/x-ocl"]

    tokens = {
        "root": [
            (r"\s+", Whitespace),
            (r"--.*?$", Comment.Single),
            (r"/\*", Comment.Multiline, "comment"),
            (r"'(?:\\.|[^'\\])*'", String.Single),
            (r"\bcontext\b", Keyword, "context"),
            (r"\binv\b", Keyword, "invariant"),
            (r"\blet\b", Keyword, "binding"),
            (r"\b(true|false|null|invalid)\b", Keyword.Constant),
            (r"\bself\b", Name.Builtin),
            (
                words(
                    (
                        "pre", "post", "body", "def", "derive", "init",
                        "if", "then", "else", "endif",
                        "and", "or", "xor", "not", "implies", "in",
                        "package", "endpackage",
                    ),
                    suffix=r"\b",
                ),
                Keyword,
            ),
            (r"(::)([A-Z][A-Z0-9_]*)", bygroups(Operator, Name.Constant)),
            (
                r"(\()(\s*)([A-Za-z_][A-Za-z0-9_]*)(\s*)(\|)",
                bygroups(Punctuation, Whitespace, Name.Variable, Whitespace, Operator),
            ),
            (r"->|\.\.|::|\.", Operator),
            (r"<>|<=|>=|[=<>+\-*/]", Operator),
            (r"[(){}\[\],:|]", Punctuation),
            (r"\b\d+\b", Number.Integer),
            (r"\b[A-Z][A-Za-z0-9_]*\b", Name.Class),
            (r"\b[a-z_][A-Za-z0-9_]*(?=\s*\()", Name.Function),
            (r"\b[a-z_][A-Za-z0-9_]*\b", Name),
        ],
        "context": [
            (r"\s+", Whitespace),
            (r"[A-Za-z_][A-Za-z0-9_]*", Name.Class, "#pop"),
        ],
        "invariant": [
            (r"\s+", Whitespace),
            (r"[A-Za-z_][A-Za-z0-9_]*", Name.Function, "#pop"),
        ],
        "binding": [
            (r"\s+", Whitespace),
            (r"[A-Za-z_][A-Za-z0-9_]*", Name.Variable, "#pop"),
        ],
        "comment": [
            (r"[^*/]+", Comment.Multiline),
            (r"\*/", Comment.Multiline, "#pop"),
            (r"[*/]", Comment.Multiline),
        ],
    }
