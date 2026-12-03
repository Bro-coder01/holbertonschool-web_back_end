#!/usr/bin/env python3
"""Deletion-resilient hypermedia pagination for a CSV dataset."""

import csv
from typing import Any, Dict, List, Optional


class Server:
    """Paginate a database of popular baby names despite deleted rows."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server without loading either cached dataset."""
        self.__dataset: Optional[List[List[str]]] = None
        self.__indexed_dataset: Optional[Dict[int, List[str]]] = None

    def dataset(self) -> List[List[str]]:
        """Return a cached dataset without its CSV header row."""
        if self.__dataset is None:
            with open(self.DATA_FILE, newline="") as data_file:
                reader = csv.reader(data_file)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]
        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List[str]]:
        """Return the dataset indexed by its original zero-based positions."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                position: row for position, row in enumerate(dataset)
            }
        return self.__indexed_dataset

    def get_hyper_index(
            self, index: Optional[int] = None,
            page_size: int = 10) -> Dict[str, Any]:
        """Return a page that skips deleted rows and retains valid rows."""
        if index is None:
            index = 0

        assert type(index) is int and 0 <= index < len(self.dataset())
        assert type(page_size) is int and page_size > 0

        indexed_dataset = self.indexed_dataset()
        data: List[List[str]] = []
        position = index
        dataset_length = len(self.dataset())

        while position < dataset_length and len(data) < page_size:
            if position in indexed_dataset:
                data.append(indexed_dataset[position])
            position += 1

        next_index = position if position < dataset_length else None
        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": next_index,
        }
