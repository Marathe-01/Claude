"""Adapter registry — the first adapter whose matches() returns True wins."""
from .amazon import AmazonAdapter
from .flipkart import FlipkartAdapter
from .generic import GenericAdapter

# Order matters: GenericAdapter is the catch-all and must stay last.
ADAPTERS = [AmazonAdapter, FlipkartAdapter, GenericAdapter]


def get_adapter(url: str):
    for adapter_cls in ADAPTERS:
        if adapter_cls.matches(url):
            return adapter_cls()
    raise ValueError(f"No adapter found for {url}")
