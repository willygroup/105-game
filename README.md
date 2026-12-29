# 105 Game

[![CI][ci-badge]][ci-workflow]
[![License: MIT][license-badge]][license-file]
[![Python 3.10+][python-badge]][python-org]

Terminal User Interface (TUI) emulation of the classic 90s **105 Premium d'Oro** arcade card slot machine, built with Python and Textual.

## Game Rules

* **Objective:** Reach a total score between **100** and **105** across the 5 card slots (ideally **21** on every slot).
* **Gameplay:**
  1. Press **START** to draw a card from a standard 52-card deck (`2–10`, `J`, `Q`, `K` worth `10`, and `A` worth `11` or `1`).
  2. Click one of the 5 slots to place the drawn card.
  3. If any slot exceeds **21**, the game ends in a **BOOM!** (loss).
* **Aces & Flashing Slots:**
  * Placing an Ace (`A`) into a slot with a value below `11` adds **11** and sets the slot to **flashing** (`*`), meaning the Ace can automatically downgrade to **1** if a subsequent card would otherwise push the slot over `21`.
  * Otherwise, an Ace counts as **1**.
* **5-Card Bonus:**
  * If a slot reaches **5 or more cards** with a real value `<= 21`, its displayed score becomes **21** while keeping its lower internal value so you can continue placing cards safely.
* **Payouts & Cash Out:**
  * **100–103 points:** `1` point payout (`CASH` button becomes active).
  * **104 points:** `8` points payout (`CASH` button becomes active).
  * **105 points:** `10` points payout (automatic jackpot win).

## Installation

### Prerequisites

* Python **3.10** or higher
* `pip` and `venv`

### Local Setup

```bash
git clone --recurse-submodules https://github.com/willygroup/105_game.git
cd 105_game

python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1

pip install --upgrade pip
pip install -e ".[dev]"
```

## Usage

Run the game via the installed console script or as a Python module:

```bash
105-game
# or
python -m game_105
```

### CLI Options

| Flag | Description |
| :--- | :--- |
| `--debug` | Display internal slot values (`real_value`) and card counts (`n_cards`) below each slot. |
| `--no-sound` | Disable MP3 sound effects. |
| `--lang <locale>` | Override interface language (e.g., `it_IT`, `en_US`). |
| `--version` | Show the package version and exit. |

### Configuration (`files/config.json`)

Default runtime settings are stored in `files/config.json`:

```json
{
  "language": "auto",
  "sound_enabled": true,
  "debug_mode": false
}
```

## API Reference

* `game_105.card_slot.CardSlot`: Manages single-slot state (`shown_value`, `real_value`, `n_cards`, `flashing`, `busted`) and card addition rules.
* `game_105.game_model.GameModel`: Manages the 5 `CardSlot` instances, deck drawing, total calculation, bust prediction, and cash-out eligibility.
* `game_105.game_controller.GameController`: Exposes game actions (`restart`, `draw_a_card`, `add_card_to_slot`, `get_winning_value`, `get_slot_values`) to the UI layer.
* `game_105.paths.Paths`: Resolves runtime assets (`files/config.json`, `files/locale`, `files/sounds`, logs) across source installs and PyInstaller bundles.

## Development & Quality Checks

Install pre-commit and pre-push hooks:

```bash
pre-commit install
```

Run quality checks and tests manually:

```bash
ruff format --check
ruff check
pylint src tests
pyright
python -m unittest discover -v -s tests -p "test_*.py"
```

### Updating Translations

```bash
xgettext --from-code=UTF-8 -o files/locale/it_IT/LC_MESSAGES/messages.po \$(git ls-files 'src/*.py')
msgfmt files/locale/it_IT/LC_MESSAGES/messages.po -o files/locale/it_IT/LC_MESSAGES/messages.mo
```

## License

Distributed under the MIT License. See [LICENSE][license-file] for details.

[ci-badge]: https://github.com/willygroup/105-game/actions/workflows/ci.yml/badge.svg
[ci-workflow]: https://github.com/willygroup/105-game/actions/workflows/ci.yml
[license-badge]: https://img.shields.io/badge/License-MIT-yellow.svg
[license-file]: LICENSE
[python-badge]: https://img.shields.io/badge/python-3.10%2B-blue.svg
[python-org]: https://www.python.org/downloads/
