# Minimal shim for a2a.client.client_factory to satisfy imports.
# Replace with real implementation later if available.
from typing import Any

class ClientFactory:
    """Placeholder ClientFactory."""
    @staticmethod
    def create(config: Any = None, *args, **kwargs) -> Any:
        # Return a simple client-like dict or object.
        # If your code expects methods, you can expand this to return an object with them.
        return {"created_with": {"config": config, "args": args, "kwargs": kwargs}}
