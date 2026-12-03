#!/usr/bin/env python3
"""Display statistics for Nginx logs stored in MongoDB."""

from pymongo import MongoClient


def main() -> None:
    """Print Nginx log totals, HTTP-method totals, and status checks."""
    collection = MongoClient().logs.nginx
    print("{} logs".format(collection.count_documents({})))
    print("Methods:")

    for method in ["GET", "POST", "PUT", "PATCH", "DELETE"]:
        count = collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))

    status_checks = collection.count_documents({
        "method": "GET",
        "path": "/status",
    })
    print("{} status check".format(status_checks))


if __name__ == "__main__":
    main()
