from kubersim.models.cluster import Cluster
from kubersim.ui.renderer import Renderer


class Menu:
    """Simple menu state that the TUI can swap between with keys."""

    def __init__(self, renderer: Renderer, cluster: Cluster) -> None:
        self.renderer = renderer
        self.cluster = cluster
        self.items = {
            "1": ("Architecture Intro", self._architecture_text),
            "2": ("Scheduling Intro", self._scheduling_text),
        }
        self.selected_key = "1"

    def select(self, key: str) -> None:
        if key in self.items:
            self.selected_key = key

    def render(self) -> str:
        lines = ["Menu", ""]
        for key, (label, _) in self.items.items():
            prefix = ">" if key == self.selected_key else " "
            lines.append(f"{prefix} [{key}] {label}")

        lines.append("")
        lines.append(self.items[self.selected_key][1]())
        return "\n".join(lines)

    def _architecture_text(self) -> str:
        return "\n".join(
            [
                "Architecture Explorer",
                "",
                "This is the placeholder area for the architecture walkthrough.",
                "You can plug node, pod, deployment, and cluster views in here later.",
                "",
                self.renderer.render_cluster_summary(self.cluster),
            ]
        )

    def _scheduling_text(self) -> str:
        return "\n".join(
            [
                "Scheduling Explorer",
                "",
                "This is the placeholder area for scheduling lessons.",
                "Use it later for pending pods, constraints, and scheduling decisions.",
                "",
                self.renderer.render_cluster_summary(self.cluster),
            ]
        )
