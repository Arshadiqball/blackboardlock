"""blackboardlock — one writer at a time, with an author stamp."""
from __future__ import annotations


class Board:
    def __init__(self) -> None:
        self.entries: dict[str, dict] = {}
        self.locks: dict[str, str] = {}

    def write(self, key: str, value: str, author: str) -> None:
        if not key.strip() or not value.strip() or not author.strip():
            raise ValueError("key, value, and author required")
        holder = self.locks.get(key)
        if holder is not None and holder != author:
            raise RuntimeError(f"{key} locked by {holder}")
        self.entries[key] = {"value": value.strip(), "author": author.strip()}
        self.locks[key] = author.strip()

    def unlock(self, key: str, author: str) -> None:
        if self.locks.get(key) != author:
            raise RuntimeError("only the lock holder can unlock")
        del self.locks[key]
