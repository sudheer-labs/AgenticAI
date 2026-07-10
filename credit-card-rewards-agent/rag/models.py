
from dataclasses import dataclass
from typing import Any


@dataclass
class PDFBlock:
    text: str
    page_number: int


@dataclass
class Chunk:
    text: str
    page_number: int
    section: str
    previous_section: str
    card_name: str
    issuer: str
    chunk_type: str = "text"
    embedding: list[float] | None = None
    metadata: dict[str, Any] | None = None

    def to_metadata(self) -> dict:

        return {
            "card_name": self.card_name,
            "issuer": self.issuer,
            "page_number": self.page_number,
            "section": self.section,
            "previous_section": self.previous_section,
            "chunk_type": self.chunk_type,
            "chunk_length": len(self.text)
        }

@dataclass
class RewardRule:
    card_name: str
    spend_category: str
    reward_type: str
    reward_rate: float
    reward_unit: str
    monthly_cap: float | None = None
    annual_cap: float | None = None
    exclusion_flag: bool = False
    milestone_condition: str | None = None
    confidence_score: float = 1.0


@dataclass
class TransferPartner:
    card_name: str
    partner_name: str
    partner_type: str
    transfer_ratio: str
    minimum_points: int | None = None
    maximum_points: int | None = None
    effective_date: str | None = None
