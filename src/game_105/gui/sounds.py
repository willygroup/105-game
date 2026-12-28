import contextlib
import io
import logging
import threading
from pathlib import Path

with (
    contextlib.redirect_stdout(io.StringIO()),
    contextlib.redirect_stderr(io.StringIO()),
):
    from playsound3 import playsound

from game_105.paths import Paths

logger = logging.getLogger(__name__)


class Sounds:
    """Asynchronous sound effects player."""

    _SOUNDS: dict[str, str] = {
        "loser": "loser.mp3",
        "coin_drop": "coin_drop.mp3",
        "draw_card": "draw_card.mp3",
    }

    def __init__(self, enabled: bool = True, sounds_dir: Path | None = None) -> None:
        self.enabled: bool = enabled
        self._sounds_dir: Path = sounds_dir or Paths.get_sounds_dir()

    def play_loser(self) -> None:
        self.play("loser")

    def play_winner(self, loop_no: int) -> None:
        self.play("coin_drop", loop_no)

    def play_draw_card(self) -> None:
        self.play("draw_card")

    def _play_sound_worker(self, sound_path: Path, loop_no: int) -> None:
        if not sound_path.is_file():
            logger.warning("Sound file not found: %s", sound_path)
            return
        try:
            for _ in range(loop_no):
                playsound(str(sound_path))
        except Exception as exc:  # pylint: disable=broad-exception-caught
            logger.debug("Audio playback skipped (%s): %s", sound_path.name, exc)

    def play(self, sound: str, loop_no: int = 1) -> None:
        if not self.enabled:
            return
        filename = self._SOUNDS.get(sound)
        if not filename:
            return
        sound_path = self._sounds_dir / filename
        threading.Thread(
            target=self._play_sound_worker,
            args=(sound_path, loop_no),
            daemon=True,
        ).start()
