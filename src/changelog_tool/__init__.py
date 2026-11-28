"""changelog-tool: create towncrier-style changelog fragments."""

from .model import ChangelogError, fragment_path, validate, write_fragment

__version__ = "0.1.0"
__all__ = ["ChangelogError", "fragment_path", "validate", "write_fragment", "__version__"]
