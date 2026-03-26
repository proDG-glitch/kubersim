from dataclasses import dataclass


@dataclass
class Node:
    name: str
    cpu_capacity: int = 4
    memory_capacity: int = 16
