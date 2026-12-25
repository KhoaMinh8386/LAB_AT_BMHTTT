"""Data schemas for paper tables, validation results, and manifest entries."""

from typing import List, Literal, Optional

from pydantic import BaseModel, Field


class Table4Row(BaseModel):
    purpose_rq: str
    section: str
    questions: str
    source: str
    rq_as_printed: str
    rq_as_used_in_results: str


class Table5Row(BaseModel):
    variable: str
    category_as_printed: str
    n: int = Field(ge=0)
    percent_as_printed: float = Field(ge=0.0, le=100.0)
    denominator: int = Field(gt=0)


class Table5ValidationRow(BaseModel):
    variable: str
    category_as_printed: str
    category_normalized: str
    n: int
    denominator: int
    percent_as_printed: float
    computed_percent: float
    abs_diff: float
    flag: Literal["exact", "rounding", "DISCREPANCY", "inferred"]
    notes: Optional[str] = None


class Table6Row(BaseModel):
    rank: int = Field(ge=1, le=22)
    item: str
    short_description: str
    assistance_needed_pct: float = Field(ge=0.0, le=100.0)
    ask_immediately_pct: float = Field(ge=0.0, le=100.0)
    ask_after_search_pct: float = Field(ge=0.0, le=100.0)


class ManifestItem(BaseModel):
    path: str
    source: str
    license: str
    retrieved_at: str
    method: str
    sha256: str
    schema_name: str
    row_count: int
    data_origin: Literal["paper_aggregate", "public_doc", "synthetic"]


class ManifestFile(BaseModel):
    version: str
    project: str
    generated_at: str
    files: List[ManifestItem]
