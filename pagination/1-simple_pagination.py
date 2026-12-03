#!/usr/bin/env python3
"""Simple pagination for the popular baby names dataset."""

import csv
from typing import List, Optional, Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and exclusive end indexes for a requested page."""
    start_index = (page - 1) * page_size
    end_index = page * page_size
    return (start_index, end_index)


class Server:
    """Paginate a database of popular baby names."""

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
