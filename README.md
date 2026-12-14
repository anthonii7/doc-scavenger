# Documentation Scavenger Hunt

## Part 1: Answers from the GitHub REST API docs

| Question | Answer |
|---|---|
| Endpoint to search repositories | `GET https://api.github.com/search/repositories` |
| Query params to sort by stars | `sort=stars` and `order=desc` (desc is the default). `q` is required for the search terms |
| Rate limit for unauthenticated search | 10 requests per minute |
| Recommended Accept header | `Accept: application/vnd.github+json` (the guided example uses the older `application/vnd.github.v3+json`, which still works) |

## Part 2: Code

`doc_scavenger.py` searches `q=org:google&sort=stars&order=desc&per_page=3`, prints each repo's name, description, star count and language, then prints `X-RateLimit-Remaining` from the response headers.

```
pip install requests
python doc_scavenger.py
```
