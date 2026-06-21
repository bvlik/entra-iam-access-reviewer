"""Abstract base for access-review checks."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from ..models import Finding

if TYPE_CHECKING:
    from ..config import Settings
    from ..graph import GraphClient


class Check(ABC):
    id: str
    title: str

    @abstractmethod
    def run(self, client: GraphClient, settings: Settings) -> list[Finding]:
        raise NotImplementedError
