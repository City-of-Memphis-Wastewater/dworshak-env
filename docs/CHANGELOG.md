# Changelog

All notable changes to this project will be documented in this file.

The format is (read: strives to be) based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [0.1.9] – 2026-12-28
### Changed:
- Lint with flake8, black, isort, and pyright.
- Add TYPE_CHECKING exposure in __init__.py
- Add __init__.pyi and empty py.typed file for typing.

---

## [0.1.8] – 2026-06-04
### Changed:
- Logging improved to handle verbose and debug flags, and removed from redundant CLI commands.
- configure_logging_for_application(), with INTENT=subapp
- Ensure uv extra deps for github runners.

---

## [0.1.7] – 2026-03-25
### Changed:
- Fixed typo, PACKAGE_NAMW

---

## [0.1.6] – 2026-03-6
### Changed:
- Remove logging_setup.py in favor of `logger = logging.getLogger(__name__)` in core.py
- Stabilize stderr vs stdout separation.

### Fixed:
- Use `raise typer.Exit(code=1)` instead of `return` in cli.py.
- Maintain README.md.

---

## [0.1.5] – 2026-02-27
### Added:
- list and remove commands added to the cli.py file.
- Adjust the core.py logic to enable the list and remove commands.
 
---

## [0.1.4] – 2026-02-14
### Changed:
- 'key' keyword used in dworshak-env 0.1.4, rather than 'item' 

---

## [0.1.3] – 2026-02-14
### Fixed:
- Reference core.py and not dworhak_env.py to import DworshakEnv. Fixed in cli.py, cli_stdlib.py, and README.md.

### Internal:
- We need to release and then update dwroshak and dworshak-prompt to fix downstream. References to "key" key are correct.

---

## [0.1.2] – 2026-02-13
### Added:
- core.py
- cli.py content migrated and altered from dworshak-config
- cli_stdlib.py content migrated and altered from dworshak-config

---

## [0.1.1] – 2026-02-13
### Added:
- Publish to PyPI
- Flesh out __init__ to include dworshak_env and DworshakEnv
