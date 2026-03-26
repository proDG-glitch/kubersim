from dataclasses import dataclass


@dataclass
class Pod:
    name: str
    cpu_request: int = 1
    memory_request: int = 1
    assigned_node: str | None = None
