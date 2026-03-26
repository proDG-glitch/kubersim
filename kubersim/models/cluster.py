from dataclasses import dataclass, field

from kubersim.models.deployment import Deployment
from kubersim.models.node import Node
from kubersim.models.pod import Pod


@dataclass
class Cluster:
    name: str
    nodes: list[Node] = field(default_factory=list)
    pods: list[Pod] = field(default_factory=list)
    deployments: list[Deployment] = field(default_factory=list)
