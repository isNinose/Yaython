"""Versioned report data. These functions do not instantiate a Client or use the network."""
from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from importlib.resources import files
from typing import Any, Literal

Source = Literal["csv179", "csv194", "android"]


@dataclass(frozen=True)
class Operation:
    service: str
    name: str
    method: str
    path: str
    sources: tuple[Source, ...]


def _read() -> dict[str, Any]:
    return json.loads(files(__package__).joinpath("snapshot.json").read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def _index() -> tuple[Operation, ...]:
    return tuple(Operation(**{**row, "sources": tuple(row["sources"])})
                 for row in _read()["operations"])


def search(query: str = "", *, service: str | None = None,
           source: Source | None = None, method: str | None = None) -> tuple[Operation, ...]:
    """Search implemented SDK operations only. A source match is not a live API test."""
    term = query.casefold().strip()
    return tuple(op for op in _index()
                 if (service is None or op.service == service)
                 and (source is None or source in op.sources)
                 and (method is None or op.method == method.upper())
                 and term in f"{op.service} {op.name} {op.method} {op.path}".casefold())


def summary() -> dict[str, Any]:
    """Return a fresh copy of the aggregate counts and source provenance."""
    info = _read()
    rows = info.pop("operations")
    info["sdk"] = {
        "services": len({row["service"] for row in rows}),
        "operations": len(rows),
        "paths": len({row["path"] for row in rows}),
        "matches": dict(Counter(s for row in rows for s in row["sources"])),
    }
    info["severity"] = dict(Counter(info["findings"].values()))
    return info
