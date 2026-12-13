"""Three entry points the backend calls. See ``docs/backend_packages.md``."""

from ai.packages.events import detect_events
from ai.packages.index import index_video
from ai.packages.search import search

__all__ = ["detect_events", "index_video", "search"]
