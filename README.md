# simple-agent-tools

A small, dependency-free collection of helpers for building LLM/agent prototypes in Python.

## What's inside

- `chunk_text(text, size, overlap)` — split long documents into overlapping chunks for RAG.
- `retry(times, delay)` — a tiny retry decorator for flaky network calls.
- `slugify(text)` — turn a title into a URL-safe slug.
- `estimate_tokens(text)` — a rough token estimate (about 4 characters per token for English, 1.5 for CJK).

## Usage

```python
from tools import chunk_text, estimate_tokens

doc = "..."  # your long text
chunks = chunk_text(doc, size=1200, overlap=120)
print(len(chunks), estimate_tokens(doc))
```

## Why

Agent prototypes often need the same few utilities. This repo keeps them small, readable and easy to copy into a project. No dependencies, no framework.

## License

MIT