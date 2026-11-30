"""Flaky API test — common smells.

Run: pytest examples/api/before_flaky.py -v
"""
import time
import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_create_post_flaky():
    # SMELL: no baseline verification — assumes API is clean and reachable
    payload = {"title": "foo", "body": "bar", "userId": 1}

    # SMELL: no timeout on the request
    r = requests.post(f"{BASE}/posts", json=payload)

    # SMELL: static sleep instead of polling for a condition
    # (this API is synchronous, so the sleep is pure waste)
    time.sleep(2)

    # SMELL: weak oracle — only checks status code, not the returned resource
    # A 201 with an empty body or wrong data would pass
    assert r.status_code == 201

    # SMELL: no cleanup — leaves test data on the server
    # SMELL: no verification the resource actually exists after creation
    # SMELL: order-dependent — if run twice, the second may behave differently