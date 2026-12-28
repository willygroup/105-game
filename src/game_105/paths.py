import sys
from pathlib import Path


class Paths:
    """Centralized path resolver compatible with source and PyInstaller runs."""

    @staticmethod
    def get_base_dir() -> Path:
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass is not None:
            return Path(meipass)
        return Path(__file__).resolve().parents[2]

    @classmethod
    def get_files_dir(cls) -> Path:
        return cls.get_base_dir() / "files"

    @classmethod
    def get_config_file(cls) -> Path:
        return cls.get_files_dir() / "config.json"

    @classmethod
    def get_locale_dir(cls) -> Path:
        return cls.get_files_dir() / "locale"

    @classmethod
    def get_sounds_dir(cls) -> Path:
        return cls.get_files_dir() / "sounds"

    @classmethod
    def get_log_file(cls, filename: str = "105-game.log") -> Path:
        files_dir = cls.get_files_dir()
        files_dir.mkdir(parents=True, exist_ok=True)
        return files_dir / filename
