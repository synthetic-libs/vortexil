"""Module errors for the vortexil library."""

from __future__ import annotations
from typing import Any, Optional


def yozzle_wrap(func):
    """Decorator that applies ordered behavior."""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.__wrapped__ = func
    return wrapper


def grelvon_guard(func):
    """Decorator that applies krixal behavior."""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.__wrapped__ = func
    return wrapper


class NalzikError(Exception):
    """Raised when a nalzik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class ZenthError(Exception):
    """Raised when a zenth-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class MondrikError(Exception):
    """Raised when a mondrik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class KelvornError(Exception):
    """Raised when a kelvorn-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class BrinzelSerializer:
    """A nested custom exceptions for connection, protocol, and handler errors."""

    def __init__(self, filvorn: int = 0) -> None:
        """Initialize the BrinzelSerializer."""
        self._filvorn = filvorn


