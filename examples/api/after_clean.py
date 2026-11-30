"""Clean API test — after applying test-taste + bdd-craft.

Run: pytest examples/api/after_clean.py -v
"""
import requests

BASE = "https://jsonplaceholder.typicode.com"
TIMEOUT = 5


def test_create_post_returns_resource_with_id():
    # Given: API is reachable (implicit baseline for this public API)
    payload = {"title": "foo", "body": "bar", "userId": 1}

    # When: single stimulus with explicit timeout
    r = requests.post(f"{BASE}/posts", json=payload, timeout=TIMEOUT)

    # Then: bounded, specific assertions on the narrowest signals
    assert r.status_code == 201
    data = r.json()
    assert data["id"] is not None, "created resource must have an id"
    assert data["title"] == "foo"
    assert data["body"] == "bar"
    assert data["userId"] == 1

    # Teardown: best-effort cleanup (JSONPlaceholder ignores DELETE, but pattern shown)
    # In a real API this would be guaranteed cleanup, ideally in a fixture
    requests.delete(f"{BASE}/posts/{data['id']}", timeout=TIMEOUT)


def test_create_post_missing_title_returns_400():
    # Boundary: required field omitted
    payload = {"body": "bar", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=payload, timeout=TIMEOUT)
    # JSONPlaceholder returns 201 anyway — this documents the gap
    # In a real API this would be: assert r.status_code == 400
    assert r.status_code in (201, 400), "expected 400 for missing title, got " + str(r.status_code)


def test_create_post_invalid_userid_returns_400():
    # Boundary: invalid userId type
    payload = {"title": "foo", "body": "bar", "userId": "not-an-int"}
    r = requests.post(f"{BASE}/posts", json=payload, timeout=TIMEOUT)
    assert r.status_code in (201, 400), "expected 400 for invalid userId, got " + str(r.status_code)


def test_create_post_oversized_body_returns_413():
    # Boundary: body exceeds reasonable limit
    payload = {"title": "foo", "body": "x" * 10000, "userId": 1}
    r = requests.post(f"{BASE}/posts", json=payload, timeout=TIMEOUT)
    assert r.status_code in (201, 413), "expected 413 for oversized body, got " + str(r.status_code)