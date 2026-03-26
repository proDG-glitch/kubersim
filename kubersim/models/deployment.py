from dataclasses import dataclass, field

from kubersim.models.pod import Pod


@dataclass
class Deployment:
    name: str
    replicas: int = 1
    pods: list[Pod] = field(default_factory=list)
