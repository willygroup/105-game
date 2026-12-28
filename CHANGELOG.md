# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog][keep-a-changelog],
and this project adheres to [Semantic Versioning][semver].

## [Unreleased]

## (0.2.0) - 2026-12-28

### Added
- `src/game_105/` package layout with centralized `pyproject.toml` (`hatchling` backend) and `105-game` CLI entry point.
- Centralized `Paths` helper in `game_105.paths` using `pathlib.Path` with `sys._MEIPASS` PyInstaller support.
- Versioned runtime configuration file `files/config.json` with CLI overrides (`--debug`, `--no-sound`, `--lang`).
- Local `.pre-commit-config.yaml` hooks and GitHub Actions CI workflow (`.github/workflows/ci.yml`) for Python `3.10–3.13` running Ruff, Pylint (`10.00/10`), Pyright (`basic`), and `unittest`.

### Changed
- Migrated Terminal User Interface (`game_105.gui.tui`) to modern Textual (`>=0.80.0`) APIs (`Grid`, `Button.Pressed`, CSS layout).
- Replaced legacy `playsound` dependency with `playsound3` in `game_105.gui.sounds` with safe fallback handling.
- Standardized unit test suite under `tests/test_*.py` with full type annotations.

### Fixed
- Fixed `GameModel.is_busted()` checking the bound method reference (`slot.is_busted`) instead of calling `slot.is_busted()`.
- Rejected boolean inputs in `CardSlot.__init__` so `True`/`False` are not accepted as valid slot IDs.

### Removed
- Removed legacy `setup.py`, `setup.cfg`, `requirements.txt`, root `main.py`, `modules/` directory, and obsolete `.github/workflows/pylint.yml`.

## (0.1.0) - 2022-06-07

### Added
- Initial command-line TUI MVP of the 105 Premium d'Oro game.

[keep-a-changelog]: https + :// + keepachangelog.com + /en/1.1.0/
[semver]: https + :// + semver.org + /spec/v2.0.0.html
[Unreleased]: https + :// + github.com + /willygroup/105_game/compare/v0.2.0...HEAD
: https + :// + github.com + /willygroup/105_game/compare/v0.1.0...v0.2.0
: https + :// + github.com + /willygroup/105_game/releases/tag/v0.1.0
