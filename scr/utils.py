"""
src/utils.py
Small utilities used across the project.
"""

from typing import Iterable, List
import pandas as pd

def safe_split_multi_entry(cell: str, sep=',') -> List[str]:
    """Split a cell that may contain comma-separated values; return trimmed items."""
    if pd.isna(cell):
        return []
    return [part.strip() for part in str(cell).split(sep) if part.strip()]

def flatten(list_of_lists: Iterable[Iterable]) -> list:
    """Flatten one level of nesting."""
    return [item for sub in list_of_lists for item in sub]
