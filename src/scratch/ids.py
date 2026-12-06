"""Unique ID generation and collision detection for Scratch 3 entities."""

from __future__ import annotations


class DuplicateIdError(ValueError):
    """Raised when an explicit ID collides with an already-registered ID."""


class IdRegistry:
    """Tracks and issues collision-free IDs across blocks, variables, lists, and broadcasts."""

    def __init__(self) -> None:
        self._used: set[str] = set()
        self._counters: dict[str, int] = {}

    def register(self, entity_id: str) -> str:
        """Register an explicit ID, raising DuplicateIdError if already in use."""
        if not entity_id or not isinstance(entity_id, str):
            raise ValueError("Entity ID must be a non-empty string.")
        if entity_id in self._used:
            raise DuplicateIdError(f"Duplicate ID detected: {entity_id!r}")
        self._used.add(entity_id)
        return entity_id

    def next_id(self, prefix: str = "id") -> str:
        """Generate and register a unique ID with the given prefix."""
        if not prefix or not isinstance(prefix, str):
            raise ValueError("Prefix must be a non-empty string.")
        count = self._counters.get(prefix, 0) + 1
        candidate = f"{prefix}_{count:04d}"
        while candidate in self._used:
            count += 1
            candidate = f"{prefix}_{count:04d}"
        self._counters[prefix] = count
        self._used.add(candidate)
        return candidate

    def is_used(self, entity_id: str) -> bool:
        """Return True if entity_id has already been registered."""
        return entity_id in self._used

    def __len__(self) -> int:
        return len(self._used)
