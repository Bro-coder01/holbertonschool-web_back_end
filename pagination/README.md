# Pagination

Python 3.9 implementations of common pagination patterns using the Holberton
popular-baby-names dataset.

## Files

- `0-simple_helper_function.py` calculates zero-based list ranges from a page
  number and a page size.
- `1-simple_pagination.py` returns one validated slice from the CSV dataset.
- `2-hypermedia_pagination.py` adds page navigation and total-page metadata.
- `3-hypermedia_del_pagination.py` retains original row indexes so removed rows
  do not make a client miss later rows.

## Dataset

Place the exact `Popular_Baby_Names.csv` file supplied with the project in this
directory before running the pagination servers. The CSV is intentionally read
at runtime and is not bundled here.
