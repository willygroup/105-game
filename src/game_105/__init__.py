"""105 Game package metadata."""

from importlib.metadata import PackageNotFoundError, packages_distributions, version

__all__ = ["__package_name__", "__version__"]


def _resolve_metadata() -> tuple[str, str]:
    dist_names = packages_distributions().get(__name__, [])
    pkg_name = dist_names[0] if dist_names else "105-game"
    try:
        return pkg_name, version(pkg_name)
    except PackageNotFoundError:
        return pkg_name, "0.0.0+unknown"


__package_name__, __version__ = _resolve_metadata()
