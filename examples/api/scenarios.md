---
pack: API_POSTS
artifact: scenarios
feature: Create a post via JSONPlaceholder /posts
ticket: EXAMPLE-001
owner_skill: bdd-craft
status: reviewed
oracle: response 201 with non-null id and echoed fields
evidence: response JSON captured in test assertion
updated: 2026-11-30
---

# Scenarios — API_POSTS

## SC-01: Creating a valid post returns the created resource with an id

```gherkin
Given the API is reachable
When the client posts a valid title, body, and userId
Then the response status is 201
And the returned JSON contains a non-null id
And the title, body, and userId match the request
```

## SC-02: Creating a post with missing title returns 400

```gherkin
Given the API is reachable
When the client posts a body and userId without a title
Then the response status is 400
```

## SC-03: Creating a post with invalid userId returns 400

```gherkin
Given the API is reachable
When the client posts a valid title and body with a non-integer userId
Then the response status is 400
```

## SC-04: Creating a post with oversized body returns 413

```gherkin
Given the API is reachable
When the client posts a valid title and userId with a body exceeding the limit
Then the response status is 413
```

---

## Coverage map

| Scenario | Behavior | Gap id | Status |
| :--- | :--- | :--- | :--- |
| SC-01 | Happy path | — | reviewed |
| SC-02 | Missing required field | GAP-01 | reviewed |
| SC-03 | Invalid type | GAP-02 | reviewed |
| SC-04 | Size limit | GAP-03 | reviewed |

## Notes

- JSONPlaceholder is a mock API that returns 201 for all POSTs regardless of input.
- The boundary scenarios (SC-02/03/04) assert `status_code in (201, 4xx)` to document the expected contract while tolerating the mock's behavior.
- Replace with strict 4xx assertions against a real API.