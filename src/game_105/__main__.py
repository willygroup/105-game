"""Command-line entry point for 105 Game."""

import argparse
import gettext
import json
import locale
import logging
import sys
from collections.abc import Callable
from typing import Any

from game_105 import __package_name__, __version__
from game_105.game_controller import GameController
from game_105.game_model import GameModel
from game_105.gui.tui import GameApp
from game_105.paths import Paths

DEFAULT_CONFIG: dict[str, Any] = {
    "language": "auto",
    "sound_enabled": True,
    "debug_mode": False,
}


def load_config() -> dict[str, Any]:
    config = dict(DEFAULT_CONFIG)
    config_path = Paths.get_config_file()
    if config_path.is_file():
        try:
            loaded = json.loads(config_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                config.update(loaded)
        except (OSError, json.JSONDecodeError):
            pass
    return config


def resolve_locale(configured_lang: str) -> str:
    if configured_lang and configured_lang != "auto":
        return configured_lang

    system_locale, _ = locale.getlocale()
    if not system_locale:
        return "en_US"
    if system_locale.startswith("Italian") or system_locale.startswith("it"):
        return "it_IT"
    return "en_US"


def setup_i18n(language: str) -> Callable[[str], str]:
    locale_dir = Paths.get_locale_dir()
    for domain in ("messages", "main"):
        try:
            translation = gettext.translation(
                domain,
                localedir=str(locale_dir),
                languages=[language],
                fallback=False,
            )
            translation.install()
            return translation.gettext
        except OSError:
            continue

    fallback = gettext.NullTranslations()
    fallback.install()
    return fallback.gettext


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog=__package_name__,
        description="Terminal emulation of the 90s 105 Premium d'Oro slot machine.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        default=None,
        help="Show real slot values and card counts.",
    )
    parser.add_argument(
        "--no-sound",
        action="store_true",
        default=False,
        help="Disable audio effects.",
    )
    parser.add_argument(
        "--lang",
        default=None,
        help="Override interface language (e.g. it_IT, en_US).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    config = load_config()

    language = resolve_locale(args.lang or str(config.get("language", "auto")))
    _ = setup_i18n(language)

    debug_mode = bool(config.get("debug_mode", False)) if args.debug is None else args.debug
    sound_enabled = bool(config.get("sound_enabled", True)) and not args.no_sound

    log_file = Paths.get_log_file(f"{__package_name__}.log")
    logging.basicConfig(
        filename=str(log_file),
        level=logging.INFO,
        format="%(asctime)-15s `%(name)s` => '%(message)s'",
    )
    logger = logging.getLogger("main")
    logger.info("App started (version=%s, lang=%s, debug=%s)", __version__, language, debug_mode)

    model = GameModel()
    controller = GameController(model)
    app = GameApp(controller=controller, debug_mode=debug_mode, sound_enabled=sound_enabled)
    app.run()

    logger.info("App closed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
