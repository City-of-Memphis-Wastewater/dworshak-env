# src/dworshak_env/__main__.py
"""Entry point for the dworshak-env Rich/Typer CLI."""

import sys

try:
    import typer  # noqa: F401
except ImportError:

    def run() -> None:
        print(
            "Please install this package with the 'typer' extra to utilize the CLI.",
            file=sys.stderr,
        )
        sys.exit(1)

else:
    from .cli import app

    def run() -> None:
        app()


if __name__ == "__main__":
    run()
