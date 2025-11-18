# Minimal shim for a2a.client.client to satisfy imports.
# This is a safe placeholder — it won't break other code.
from typing import Any

class ClientConfig:
    """Placeholder ClientConfig"""
    def __init__(self, **kwargs):
        self.config = kwargs

class ClientFactory:
    """Placeholder factory — adapt later to real client"""
    @staticmethod
    def create(*args, **kwargs) -> Any:
        # return a simple object or None; real implementation can replace this file
        return {"args": args, "kwargs": kwargs}
