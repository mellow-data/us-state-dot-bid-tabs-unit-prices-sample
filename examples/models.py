"""Typed Python dataclass and CSV/Parquet loader for US State DOT Highway Bid Tabs & Unit Prices Sample Dataset."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, List, Optional


@dataclass
class ApifyDotRecord:
    state: Optional[Any] = None
    agency: Optional[Any] = None
    contract_id: Optional[Any] = None
    letting_date: Optional[Any] = None
    county: Optional[Any] = None
    district: Optional[Any] = None
    contractor_name: Optional[Any] = None
    vendor_rank: Optional[Any] = None
    is_winning_bid: Optional[Any] = None
    pay_item_code: Optional[Any] = None
    item_description: Optional[Any] = None
    quantity: Optional[Any] = None
    unit: Optional[Any] = None
    unit_price_usd: Optional[Any] = None
    extended_amount_usd: Optional[Any] = None
    vendor_total_bid_usd: Optional[Any] = None
    pct_of_low_bid: Optional[Any] = None
    arithmetic_verified: Optional[Any] = None
    extraction_method: Optional[Any] = None


def load_sample_csv(path: Path = Path('data/sample.csv')) -> List[ApifyDotRecord]:
    with path.open('r', encoding='utf-8', newline='') as f:
        return [ApifyDotRecord(**row) for row in csv.DictReader(f)]
