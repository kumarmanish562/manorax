"""MANORAX FastAPI control-plane package."""

from manorax.api.app import create_app
from manorax.api.config import AppConfig

__all__ = ["AppConfig", "create_app"]
