"""Small helpers for LLM/agent prototypes. No dependencies."""

from __future__ import annotations

import re
import time
from functools import wraps
from typing import Callable, Iterable, TypeVar

T = TypeVar("T")


def chunk_text(text: str, size: int = 1200, overlap: int = 120) -> list[str]:
    """Split text into overlapping chunks of roughly ``size`` characters."""
    if size <= 0:
        raise ValueError("size must be positive")
    if overlap < 0 or overlap >= size:
        raise ValueError("overlap must be in [0, size)")

    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = end - overlap
    return chunks


def retry(times: int = 3, delay: float = 0.5):
    """Retry a function on exception, with linear backoff."""
    if times < 1:
        raise ValueError("times must be >= 1")

    def decorator(fn: Callable[..., T]) -> Callable[..., T]:
        @wraps(fn)
        def wrapper(*args, **kwargs) -> T:
            last: Exception | None = None
            for attempt in range(times):
                try:
                    return fn(*args, **kwargs)
                except Exception as exc:  # noqa: BLE001 - caller decides what to retry
                    last = exc
                    if attempt < times - 1:
                        time.sleep(delay * (attempt + 1))
            assert last is not None
            raise last

        return wrapper

    return decorator


def slugify(text: str) -> str:
    """Turn a title into a URL-safe slug."""
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[\s_]+", "-", text)
    return re.sub(r"-{2,}", "-", text).strip("-")


def estimate_tokens(text: str) -> int:
    """Rough token estimate: ~4 chars per token for Latin, ~1.5 for CJK."""
    cjk = len(re.findall(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]", text))
    other = len(text) - cjk
    return max(1, int(cjk / 1.5 + other / 4))


def batched(items: Iterable[T], size: int) -> Iterable[list[T]]:
    """Yield consecutive lists of at most ``size`` items."""
    if size <= 0:
        raise ValueError("size must be positive")
    batch: list[T] = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch