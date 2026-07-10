from dataclasses import dataclass, field
from typing import List


@dataclass
class SemanticBlock:
    """
    Represents one logical section of a webpage.
    """

    title: str
    level: int

    text: str

    bullet_points: List[str] = field(default_factory=list)

    tables: List[str] = field(default_factory=list)

    source: str = "website"