from kubersim.models.cluster import Cluster


class Renderer:
    """Format simulation state into text blocks for the TUI."""

    def render_cluster_summary(self, cluster: Cluster) -> str:
        lines = [f"Cluster: {cluster.name}", "", "Nodes:"]
        for node in cluster.nodes:
            lines.append(
                f"- {node.name} (cpu={node.cpu_capacity}, memory={node.memory_capacity}Gi)"
            )

        lines.append("")
        lines.append("Pods:")
        for pod in cluster.pods:
            lines.append(f"- {pod.name} -> {pod.assigned_node or 'Pending'}")

        return "\n".join(lines)
