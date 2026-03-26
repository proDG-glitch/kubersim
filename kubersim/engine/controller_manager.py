from kubersim.models.cluster import Cluster
from kubersim.models.pod import Pod


class ControllerManager:
    def reconcile(self, cluster: Cluster) -> None:
        for deployment in cluster.deployments:
            missing = deployment.replicas - len(deployment.pods)
            start_index = len(deployment.pods)
            for index in range(max(missing, 0)):
                pod = Pod(name=f"{deployment.name}-pod-{start_index + index + 1}")
                deployment.pods.append(pod)
                cluster.pods.append(pod)
