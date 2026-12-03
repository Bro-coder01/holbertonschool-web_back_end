#!/usr/bin/env python3
"""Hypermedia pagination for the popular baby names dataset."""

import csv
import math
from typing import Any, Dict, List, Optional, Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and exclusive end indexes for a requested page."""
    start_index = (page - 1) * page_size
    end_index = page * page_size
    return (start_index, end_index)


class Server:
    """Paginate a database of popular baby names with metadata."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server without loading the dataset."""
        self.__dataset: Optional[List[List[str]]] = None

    def dataset(self) -> List[List[str]]:
        """Return a cached dataset without its CSV header row."""
        if self.__dataset is None:
            with open(self.DATA_FILE, newline="") as data_file:
                reader = csv.reader(data_file)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]
        return self.__dataset

    def get_page(
            self, page: int = 1, page_size: int = 10) -> List[List[str]]:
        """Return the dataset rows belonging to one validated page."""
        assert type(page) is int and page > 0
        assert type(page_size) is int and page_size > 0

        start_index, end_index = index_range(page, page_size)
        return self.dataset()[start_index:end_index]

    def get_hyper(
            self, page: int = 1, page_size: int = 10) -> Dict[str, Any]:
        """Return one page together with its hypermedia pagination metadata."""
        data = self.get_page(page, page_size)
        total_pages = math.ceil(len(self.dataset()) / page_size)
        next_page = page + 1 if page < total_pages else None
        prev_page = page - 1 if page > 1 else None

        return {
            "page_size": len(data),
            "page": page,
            "data": data,
            "next_page": next_page,
            "prev_page": prev_page,
            "total_pages": total_pages,
        }
