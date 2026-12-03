#!/usr/bin/env python3
"""Helpers for calculating zero-based pagination ranges."""

from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and exclusive end indexes for a requested page."""
    start_index = (page - 1) * page_size
    end_index = page * page_size
    return (start_index, end_index)
