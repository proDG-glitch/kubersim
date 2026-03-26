from kubersim.engine.controller_manager import ControllerManager
from kubersim.engine.scheduler import Scheduler
from kubersim.models.cluster import Cluster
from kubersim.models.deployment import Deployment
from kubersim.models.node import Node
from kubersim.ui.app import KuberSimApp
from kubersim.ui.renderer import Renderer


class Simulator:
    def __init__(self) -> None:
        self.renderer = Renderer()
        self.scheduler = Scheduler()
        self.controller_manager = ControllerManager()

    def build_demo_cluster(self) -> Cluster:
        cluster = Cluster(name="demo-cluster")
        cluster.nodes.append(Node(name="node-1"))
        cluster.deployments.append(Deployment(name="demo-app", replicas=2))
        return cluster

    def run(self) -> None:
        cluster = self.build_demo_cluster()
        self.controller_manager.reconcile(cluster)
        self.scheduler.schedule(cluster)

        app = KuberSimApp(cluster=cluster, renderer=self.renderer)
        app.run()
