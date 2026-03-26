from kubersim.models.cluster import Cluster


class Scheduler:
    def schedule(self, cluster: Cluster) -> None:
        for pod in cluster.pods:
            if pod.assigned_node is not None:
                continue
            if cluster.nodes:
                pod.assigned_node = cluster.nodes[0].name
