"""MkDocs-only hook: warn when this book is previewed with `mkdocs serve`.

This book is built and deployed with Zensical, the Rust-based successor to
MkDocs from the Material team. MkDocs can render some things differently --
most visibly it does not rewrite relative <iframe src> paths the way
Zensical does, so an embedded demo added to a page below the docs root could
look broken under `mkdocs serve` while building fine under Zensical. This
repo has no iframe-embedded content today, but the warning is kept generic
so it still applies if any gets added later.

Zensical does not run `hooks:` from mkdocs.yml, so this only ever runs under
MkDocs. The warning is emitted for `serve` only, never for `build`, so that
`mkdocs build --strict` (the authoritative check) still passes cleanly.
"""

import logging
import sys

log = logging.getLogger("mkdocs.hooks.serve-warning")

MESSAGE = (
    "You are running `mkdocs serve`, but this book is built and deployed with "
    "Zensical.\n"
    "MkDocs can render some things differently from Zensical (for example, it "
    "does not rewrite relative <iframe src> paths), so a local MkDocs preview "
    "is not a guarantee of how the site will look once deployed.\n"
    "Use `zensical serve` from the `zensical` conda env instead."
)


def _subcommand():
    """The mkdocs subcommand actually typed: the first non-option argument."""
    return next((arg for arg in sys.argv[1:] if not arg.startswith("-")), None)


def on_startup(command, dirty):
    # `mkdocs serve --clean` reports command == "build", so also check argv.
    if command == "serve" or _subcommand() == "serve":
        log.warning(MESSAGE)
