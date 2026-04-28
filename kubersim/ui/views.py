from textual.app import ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Static
from rich.align import Align
from rich.console import Group
from rich.text import Text

from kubersim.data.text_content import (
    HOME_GUIDE_ITEMS,
    HOME_GUIDE_TITLE,
    HOME_INTRO_PARAGRAPH,
    HOME_INTRO_TITLE,
)
from kubersim.data.quiz_content import QUIZ_QUESTIONS_BY_TOPIC, QuizQuestion
from kubersim.models.cluster import Cluster
from kubersim.ui.renderer import Renderer
from kubersim.ui.state import AppState, Screen

ARCHITECTURE_COMPONENTS = {
    "1": "API Server",
    "2": "Scheduler",
    "3": "Controller Manager",
    "4": "Worker Node",
    "5": "Pod",
    "6": "Kubelet",
    "7": "Kube Proxy",
}

HOME_MENU_OPTIONS = [
    "Architecture Explorer",
    "Quiz",
    "Simulation",
    "Scenarios",
    "Help",
    "Exit",
]

ARCHITECTURE_MENU_OPTIONS = [
    "API Server",
    "Scheduler",
    "Controller Manager",
    "Worker Node",
    "Pod",
    "Kubelet",
    "Kube Proxy",
]

QUIZ_MENU_OPTIONS = [
    "Kubernetes Basics",
    "Kubernetes Architecture",
    "Pods & Workloads",
    "Kubernetes Networking",
    "Node Components",
    "Configuration",
    "Scaling",
]

QUIZ_TOPIC_DESCRIPTIONS = {
    "Kubernetes Basics": [
        "What Kubernetes is and why it is used",
        "Containers vs virtual machines",
        "Cluster concept (control plane + worker nodes)",
        "Pods as the smallest deployable unit",
        "Desired state vs actual state",
        "Declarative configuration (YAML)",
        "High-level workflow (deploy -> schedule -> run)",
        "Basic terminology (cluster, node, pod, container)",
    ],
    "Kubernetes Architecture": [
        "Control plane vs worker nodes",
        "API server as central communication point",
        "Scheduler and pod placement logic",
        "Controller manager and reconciliation loops",
        "etcd as key-value store for cluster state",
        "Interaction between components",
        "Cluster state management flow",
        "Fault tolerance and high availability basics",
    ],
    "Pods & Workloads": [
        "Pod structure and lifecycle",
        "Single-container vs multi-container pods",
        "Deployments and replica sets",
        "Scaling pods horizontally",
        "Self-healing (restart, reschedule)",
        "Rolling updates and rollbacks",
        "Labels and selectors",
        "Namespaces for isolation",
    ],
    "Kubernetes Networking": [
        "Pod-to-pod communication model",
        "Cluster networking basics (flat network)",
        "Services (ClusterIP, NodePort, LoadBalancer)",
        "kube-proxy and traffic routing",
        "DNS inside the cluster",
        "External access to pods",
        "Service discovery",
        "Network policies (basic idea)",
    ],
    "Node Components": [
        "Kubelet as node agent",
        "Container runtime (containerd, Docker)",
        "kube-proxy role on nodes",
        "Pod execution lifecycle on a node",
        "Resource management (CPU, memory)",
        "Node status reporting to control plane",
        "Health checks and monitoring",
        "CRI (Container Runtime Interface) basics",
    ],
    "Configuration": [
        "YAML manifests structure",
        "Defining resources (pods, deployments, services)",
        "ConfigMaps for configuration data",
        "Secrets for sensitive data",
        "Labels and annotations",
        "Versioning and applying configs",
        "Declarative vs imperative commands",
        "Environment variables and config injection",
    ],
    "Scaling": [
        "Horizontal scaling of pods",
        "Replica sets and desired replica count",
        "Horizontal Pod Autoscaler (HPA)",
        "Load balancing across replicas",
        "Handling increased traffic",
        "Self-healing during failures",
        "Rolling scaling updates",
        "Resource-based scaling triggers (CPU/memory)",
    ],
}

QUIZ_DESCRIPTION_HEADERS = {
    "Kubernetes Basics": "\n".join(
        [
            "▖▖▖▖▄ ▄▖▄▖▖ ▖▄▖▄▖▄▖▄▖  ▄ ▄▖▄▖▄▖▄▖▄▖            ",
            "▙▘▌▌▙▘▙▖▙▘▛▖▌▙▖▐ ▙▖▚   ▙▘▌▌▚ ▐ ▌ ▚             ",
            "▌▌▙▌▙▘▙▖▌▌▌▝▌▙▖▐ ▙▖▄▌  ▙▘▛▌▄▌▟▖▙▖▄▌            ",
        ]
    ),
    "Kubernetes Architecture": "\n".join(
        [
            "▖▖▖▖▄ ▄▖▄▖▖ ▖▄▖▄▖▄▖▄▖  ▄▖▄▖▄▖▖▖▄▖▄▖▄▖▄▖▄▖▖▖▄▖▄▖",
            "▙▘▌▌▙▘▙▖▙▘▛▖▌▙▖▐ ▙▖▚   ▌▌▙▘▌ ▙▌▐ ▐ ▙▖▌ ▐ ▌▌▙▘▙▖",
            "▌▌▙▌▙▘▙▖▌▌▌▝▌▙▖▐ ▙▖▄▌  ▛▌▌▌▙▖▌▌▟▖▐ ▙▖▙▖▐ ▙▌▌▌▙▖",
        ]
    ),
    "Pods & Workloads": "\n".join(
        [
            "▄▖▄▖▄ ▄▖  ▗   ▖  ▖▄▖▄▖▖▖▖ ▄▖▄▖▄ ▄▖             ",
            "▙▌▌▌▌▌▚   ▚▘  ▌▞▖▌▌▌▙▘▙▘▌ ▌▌▌▌▌▌▚              ",
            "▌ ▙▌▙▘▄▌  ▚▌  ▛ ▝▌▙▌▌▌▌▌▙▖▙▌▛▌▙▘▄▌             ",
        ]
    ),
    "Kubernetes Networking": "\n".join(
        [
            "▖▖▖▖▄ ▄▖▄▖▖ ▖▄▖▄▖▄▖▄▖  ▖ ▖▄▖▄▖▖  ▖▄▖▄▖▖▖▄▖▖ ▖▄▖",
            "▙▘▌▌▙▘▙▖▙▘▛▖▌▙▖▐ ▙▖▚   ▛▖▌▙▖▐ ▌▞▖▌▌▌▙▘▙▘▐ ▛▖▌▌ ",
            "▌▌▙▌▙▘▙▖▌▌▌▝▌▙▖▐ ▙▖▄▌  ▌▝▌▙▖▐ ▛ ▝▌▙▌▌▌▌▌▟▖▌▝▌▙▌",
        ]
    ),
    "Node Components": "\n".join(
        [
            "▖ ▖▄▖▄ ▄▖  ▄▖▄▖▖  ▖▄▖▄▖▖ ▖▄▖▖ ▖▄▖▄▖            ",
            "▛▖▌▌▌▌▌▙▖  ▌ ▌▌▛▖▞▌▙▌▌▌▛▖▌▙▖▛▖▌▐ ▚             ",
            "▌▝▌▙▌▙▘▙▖  ▙▖▙▌▌▝ ▌▌ ▙▌▌▝▌▙▖▌▝▌▐ ▄▌            ",
        ]
    ),
    "Configuration": "\n".join(
        [
            "▄▖▄▖▖ ▖▄▖▄▖▄▖▖▖▄▖▄▖▄▖▄▖▄▖▖ ▖                   ",
            "▌ ▌▌▛▖▌▙▖▐ ▌ ▌▌▙▘▌▌▐ ▐ ▌▌▛▖▌                   ",
            "▙▖▙▌▌▝▌▌ ▟▖▙▌▙▌▌▌▛▌▐ ▟▖▙▌▌▝▌                   ",
        ]
    ),
    "Scaling": "\n".join(
        [
            "▄▖▄▖▄▖▖ ▄▖▖ ▖▄▖                                ",
            "▚ ▌ ▌▌▌ ▐ ▛▖▌▌                                 ",
            "▄▌▙▖▛▌▙▖▟▖▌▝▌▙▌                                ",
        ]
    ),
}

PERCENT_GLYPHS = {
    "1": [
        " ████",
        "▒▒███",
        " ▒███",
        " ▒███",
        " ▒███",
        " ▒███",
        " █████",
        "▒▒▒▒▒",
    ],
    "2": [
        "  ████████",
        " ███▒▒▒▒███",
        "▒▒▒    ▒███",
        "   ███████",
        "  ███▒▒▒▒",
        " ███      █",
        "▒██████████",
        "▒▒▒▒▒▒▒▒▒▒",
    ],
    "3": [
        "  ████████",
        " ███▒▒▒▒███",
        "▒▒▒    ▒███",
        "   ██████▒",
        "  ▒▒▒▒▒▒███",
        " ███   ▒███",
        "▒▒████████",
        " ▒▒▒▒▒▒▒▒",
    ],
    "4": [
        " █████ █████",
        "▒▒███ ▒▒███",
        " ▒███  ▒███ █",
        " ▒███████████",
        " ▒▒▒▒▒▒▒███▒█",
        "       ▒███▒",
        "       █████",
        "      ▒▒▒▒▒",
    ],
    "5": [
        " ██████████",
        "▒███▒▒▒▒▒▒█",
        "▒███     ▒",
        "▒█████████",
        "▒▒▒▒▒▒▒▒███",
        " ███   ▒███",
        "▒▒████████",
        " ▒▒▒▒▒▒▒▒",
    ],
    "6": [
        "  ████████",
        " ███▒▒▒▒███",
        "▒███   ▒▒▒",
        "▒█████████",
        "▒███▒▒▒▒███",
        "▒███   ▒███",
        "▒▒████████",
        " ▒▒▒▒▒▒▒▒",
    ],
    "7": [
        " ██████████",
        "▒███▒▒▒▒███",
        "▒▒▒    ███",
        "      ███",
        "     ███",
        "    ███",
        "   ███",
        "  ▒▒▒",
    ],
    "8": [
        "  ████████",
        " ███▒▒▒▒███",
        "▒███   ▒███",
        "▒▒████████",
        " ███▒▒▒▒███",
        "▒███   ▒███",
        "▒▒████████",
        " ▒▒▒▒▒▒▒▒",
    ],
    "9": [
        "  ████████",
        " ███▒▒▒▒███",
        "▒███   ▒███",
        "▒▒█████████",
        " ▒▒▒▒▒▒▒███",
        " ███   ▒███",
        "▒▒████████",
        " ▒▒▒▒▒▒▒▒",
    ],
    "0": [
        "    █████",
        "  ███▒▒▒███",
        " ███   ▒▒███",
        "▒███    ▒███",
        "▒███    ▒███",
        "▒▒███   ███",
        " ▒▒▒█████▒",
        "   ▒▒▒▒▒▒",
    ],
    "%": [
        " ███    ███",
        "▒███   ▒███",
        "     ▒███",
        "    ███▒",
        "  ▒███",
        " ███▒",
        "▒███   ▒███",
        " ▒▒▒    ▒▒▒",
    ],
}

QUESTION_SEPARATOR_GLYPH = [
    "▌",
    "▌",
    "▌",
    "▘",
    "",
]

QUESTION_COUNTER_GLYPHS = {
    "0": ["▄▖", "▛▌", "█▌", ""],
    "1": ["▗", "▜", "▟▖", ""],
    "2": ["▄▖", "▄▌", "▙▖", ""],
    "3": ["▄▖", "▄▌", "▄▌", ""],
    "4": ["▖▖", "▙▌", " ▌", ""],
    "5": ["▄▖", "▙▖", "▄▌", ""],
    "6": ["▄▖", "▙▖", "▙▌", ""],
    "7": ["▄▖", " ▌", " ▌", ""],
    "8": ["▄▖", "▙▌", "▙▌", ""],
    "9": ["▄▖", "▙▌", "▄▌", ""],
    "/": QUESTION_SEPARATOR_GLYPH,
}

QUIZ_MENU_LOGO = "\n".join(
    [
        "                               █                               ",
        "                           █████████                           ",
        "                       █████████████████                       ",
        "                   █████████████████████████                   ",
        "               █████████████████████████████████               ",
        "           ███████████████████   ███████████████████           ",
        "       ███████████████████████   ███████████████████████       ",
        "      █████████████████████████ █████████████████████████      ",
        "      █████████████████████         █████████████████████      ",
        "     ████████   ███████                 ███████   ████████     ",
        "     █████████    ██      ████   ████      ██    █████████     ",
        "     ████████████      ███████   ███████      ████████████     ",
        "    █████████████       ██████   ██████       █████████████    ",
        "    ████████████    █     ████   ████     █    ████████████    ",
        "   █████████████   ████                 ████   █████████████   ",
        "   ████████████    ██████             ██████    ████████████   ",
        "  █████████████   ███████     ███     ███████   █████████████  ",
        "  █████████████   ██          ███          ██   █████████████  ",
        "  ████████████                                   ████████████  ",
        " ████████          ████████         ████████          ████████ ",
        " ███████████████    ██████     █     ██████    ███████████████ ",
        " ████████████████    █████    ███    █████    ████████████████ ",
        "   ███████████████     ██    █████    ██     ███████████████   ",
        "    ████████████████        ███████        ████████████████    ",
        "      ████████████████                   ████████████████      ",
        "       ████████████████                 ████████████████       ",
        "         █████████████  ███████████████  █████████████         ",
        "          ███████████   ███████████████   ███████████          ",
        "            ███████████████████████████████████████            ",
        "             █████████████████████████████████████             ",
        "               █████████████████████████████████               ",
        "                ███████████████████████████████                ",
        "                   █████████████████████████                   ",
    ]
)

ARCHITECTURE_HEADERS = {
    "API Server": "\n".join(
        [
            "▄▖▄▖▄▖  ▄▖▄▖▄▖▖▖▄▖▄▖                    ",
            "▌▌▙▌▐   ▚ ▙▖▙▘▌▌▙▖▙▘                    ",
            "▛▌▌ ▟▖  ▄▌▙▖▌▌▚▘▙▖▌▌                    ",
        ]
    ),
    "Scheduler": "\n".join(
        [
            "▄▖▄▖▖▖▄▖▄ ▖▖▖ ▄▖▄▖                      ",
            "▚ ▌ ▙▌▙▖▌▌▌▌▌ ▙▖▙▘                      ",
            "▄▌▙▖▌▌▙▖▙▘▙▌▙▖▙▖▌▌                      ",
        ]
    ),
    "Controller Manager": "\n".join(
        [
            "▄▖▄▖▖ ▖▄▖▄▖▄▖▖ ▖ ▄▖▄▖  ▖  ▖▄▖▖ ▖▄▖▄▖▄▖▄▖",
            "▌ ▌▌▛▖▌▐ ▙▘▌▌▌ ▌ ▙▖▙▘  ▛▖▞▌▌▌▛▖▌▌▌▌ ▙▖▙▘",
            "▙▖▙▌▌▝▌▐ ▌▌▙▌▙▖▙▖▙▖▌▌  ▌▝ ▌▛▌▌▝▌▛▌▙▌▙▖▌▌",
        ]
    ),
    "Worker Node": "\n".join(
        [
            "▖  ▖▄▖▄▖▖▖▄▖▄▖  ▖ ▖▄▖▄ ▄▖               ",
            "▌▞▖▌▌▌▙▘▙▘▙▖▙▘  ▛▖▌▌▌▌▌▙▖               ",
            "▛ ▝▌▙▌▌▌▌▌▙▖▌▌  ▌▝▌▙▌▙▘▙▖               ",
        ]
    ),
    "Pod": "\n".join(
        [
            "▄▖▄▖▄                                   ",
            "▙▌▌▌▌▌                                  ",
            "▌ ▙▌▙▘                                  ",
        ]
    ),
    "Kubelet": "\n".join(
        [
            "▖▖▖▖▄ ▄▖▖ ▄▖▄▖      ",
            "▙▘▌▌▙▘▙▖▌ ▙▖▐       ",
            "▌▌▙▌▙▘▙▖▙▖▙▖▐       ",
        ]
    ),
    "Kube Proxy": "\n".join(
        [
            "▖▖▖▖▄ ▄▖  ▄▖▄▖▄▖▖▖▖▖",
            "▙▘▌▌▙▘▙▖  ▙▌▙▘▌▌▚▘▌▌",
            "▌▌▙▌▙▘▙▖  ▌ ▌▌▙▌▌▌▐ ",
        ]
    ),
}

ARCHITECTURE_MENU_ART = [
    " █████       ████████          ",
    "░░███       ███░░░░███         ",
    " ░███ █████░███   ░███   █████ ",
    " ░███░░███ ░░████████   ███░░  ",
    " ░██████░   ███░░░░███ ░░█████ ",
    " ░███░░███ ░███   ░███  ░░░░███",
    " ████ █████░░████████   ██████ ",
    "░░░░ ░░░░░  ░░░░░░░░   ░░░░░░  ",
]

ARCHITECTURE_EXPLANATIONS = {
    "API Server": (
        "The Kubernetes API Server is the central entry point of the cluster and "
        "acts as the only component that other parts of the system communicate "
        "with directly. Whenever you create, update, or delete anything in "
        "Kubernetes, the request goes through the API server, which validates it "
        "and stores the desired state in the cluster's database. It does not "
        "execute workloads itself; it only serves as the authoritative interface "
        "and source of truth for the system."
    ),
    "Scheduler": (
        "The Kubernetes Scheduler is responsible for deciding where workloads "
        "should run. When a new Pod is created and has no assigned node, the "
        "scheduler evaluates all available nodes and selects the most suitable "
        "one based on resource availability, constraints, and policies. Its role "
        "is purely decision-making; it assigns Pods to nodes but does not run "
        "them."
    ),
    "Controller Manager": (
        "The Kubernetes Controller Manager ensures that the actual state of the "
        "cluster matches the desired state stored in the API server. It does this "
        "by running multiple control loops called controllers, which continuously "
        "monitor the system and take corrective actions when something deviates. "
        "For example, if a Pod crashes or a replica is missing, the controller "
        "manager detects this and initiates actions to restore the expected "
        "state."
    ),
    "Worker Node": (
        "A worker node is the machine where the actual workloads run. It is not "
        "part of the control plane but executes the tasks assigned to it. Each "
        "worker node runs components like the kubelet, which communicates with "
        "the API server and ensures that the containers defined in Pods are "
        "running as expected, and a container runtime that actually starts and "
        "manages the containers. In essence, the control plane (API server, "
        "scheduler, controller manager) decides what should happen, while the "
        "worker node is where that decision is carried out."
    ),
    "Pod": (
        "A Kubernetes Pod is the smallest unit of deployment in Kubernetes and "
        "represents a running instance of one or more containers. Containers "
        "inside the same Pod share the same network namespace, meaning they "
        "have the same IP address and can communicate with each other directly "
        "via localhost, and they can also share storage volumes. In most cases, "
        "a Pod contains a single main container, but it can include multiple "
        "tightly coupled containers that need to run together. Pods are "
        "ephemeral by design; if one fails, Kubernetes replaces it with a new "
        "one to maintain the desired state."
    ),
    "Kubelet": (
        "The Kubelet is the primary agent running on every worker node. Its "
        "responsibility is to ensure that the containers described in Pods "
        "assigned to that node are actually running and healthy. It "
        "continuously communicates with the API server to receive Pod "
        "specifications, then works with the container runtime to start, stop, "
        "and monitor containers. It also reports the node and Pod status back "
        "to the control plane, making it a key component that bridges the "
        "control plane's decisions with actual execution on the node."
    ),
    "Kube Proxy": (
        "The Kube-proxy is responsible for networking and traffic routing "
        "inside the cluster. It runs on each worker node and maintains network "
        "rules that allow communication between Pods and Services. Instead of "
        "forwarding traffic itself, it configures the system's networking "
        "layer (typically using iptables or IPVS) so that requests to a "
        "Service are automatically routed to the correct Pod endpoints. This "
        "enables load balancing and stable networking, ensuring that Pods can "
        "communicate reliably even as they are created, destroyed, or moved."
    ),
}

ARCHITECTURE_ROLE_SUMMARIES = {
    "API Server": "Central entry point that validates requests and stores the cluster's desired state.",
    "Scheduler": "Selects the best node for each Pod based on resources and constraints.",
    "Controller Manager": "Continuously ensures the actual cluster state matches the desired state.",
    "Worker Node": "Machine that runs workloads and executes instructions from the control plane.",
    "Kubelet": "Ensures containers in assigned Pods are running and reports status back.",
    "Kube Proxy": "Manages networking rules to route traffic between Services and Pods.",
    "Pod": "Encapsulates one or more containers running together on a node.",
}

ARCHITECTURE_SELECTION_TARGETS = {
    "API Server": ("#api-server-box",),
    "Scheduler": ("#scheduler-box",),
    "Controller Manager": ("#controller-manager-box",),
    "Worker Node": ("#worker-node-1", "#worker-node-2"),
    "Pod": ("#pod-a", "#pod-b", "#pod-c", "#pod-d"),
    "Kubelet": ("#kubelet-1", "#kubelet-2"),
    "Kube Proxy": ("#kube-proxy-1", "#kube-proxy-2"),
}


class WorkerNodeDiagram(Vertical):
    def __init__(self, node_number: str, pod_names: tuple[str, str]) -> None:
        super().__init__(id=f"worker-node-{node_number}", classes="diagram-node")
        self.node_number = node_number
        self.pod_names = pod_names

    def compose(self) -> ComposeResult:
        yield Static(f"Worker Node {self.node_number}", classes="diagram-node-title")
        with Horizontal(classes="diagram-pod-row"):
            yield Static(self.pod_names[0], id=f"pod-{self.pod_names[0][-1].lower()}", classes="diagram-box diagram-pod")
            yield Static(self.pod_names[1], id=f"pod-{self.pod_names[1][-1].lower()}", classes="diagram-box diagram-pod")
        with Horizontal(classes="diagram-service-row"):
            yield Static("kubelet", id=f"kubelet-{self.node_number}", classes="diagram-box diagram-service")
            yield Static("kube-proxy", id=f"kube-proxy-{self.node_number}", classes="diagram-box diagram-service")


class ArchitectureDiagram(Container):
    def compose(self) -> ComposeResult:
        with Vertical(id="diagram-root"):
            with Vertical(classes="diagram-section", id="diagram-control-plane"):
                yield Static("Control Plane", classes="diagram-section-title")
                with Vertical(id="control-plane-content"):
                    with Horizontal(id="control-plane-top-row"):
                        yield Static("Scheduler", id="scheduler-box", classes="diagram-box control-plane-box compact-label")
                        yield Static("API\nServer", id="api-server-box", classes="diagram-box control-plane-box compact-label")
                        yield Static(
                            "Controller\nManager",
                            id="controller-manager-box",
                            classes="diagram-box control-plane-box compact-label",
                        )
                        yield Static("etcd", id="etcd-box", classes="diagram-box control-plane-box compact-label")
            with Vertical(classes="diagram-section", id="diagram-worker-nodes"):
                yield Static("Worker Nodes", classes="diagram-section-title")
                with Horizontal(id="worker-node-row"):
                    yield WorkerNodeDiagram("1", ("Pod A", "Pod B"))
                    yield WorkerNodeDiagram("2", ("Pod C", "Pod D"))

    def set_selected_option(self, selected_option: str) -> None:
        for selector in ARCHITECTURE_SELECTION_TARGETS.values():
            for target in selector:
                self.query_one(target).remove_class("selected")

        for target in ARCHITECTURE_SELECTION_TARGETS.get(selected_option, ()):
            self.query_one(target).add_class("selected")


class ThickProgressBar(Static):
    """Reusable four-row ASCII progress bar for quiz screens."""

    def __init__(self, total_questions: int = 25, **kwargs) -> None:
        super().__init__(**kwargs)
        self.total_questions = total_questions
        self.answered_questions = 0
        self.update(self._render_progress())

    def reset_progress(self, answered_questions: int = 0) -> None:
        """Resets the bar to a known quiz state without implying an answer event."""

        self.answered_questions = max(0, min(answered_questions, self.total_questions))
        self.update(self._render_progress())

    def update_progress(self, answered_questions: int) -> None:
        """Updates the visual progress after a quiz answer is confirmed."""

        self.answered_questions = max(0, min(answered_questions, self.total_questions))
        self.update(self._render_progress())

    def on_resize(self) -> None:
        """Re-renders the bar so all four rows match the current drawable width."""

        self.update(self._render_progress())

    def _render_progress(self) -> Text:
        """Renders a thick full-width ASCII progress bar using four aligned rows."""

        available_width = max(self.size.width, 1)
        filled_width = (self.answered_questions * available_width) // self.total_questions
        empty_width = available_width - filled_width
        bar = f"{'█' * filled_width}{'░' * empty_width}"
        bar_style = "bold #b6e6ff"

        content = Text()
        for row_index in range(4):
            content.append(bar, style=bar_style)
            if row_index < 3:
                content.append("\n")
        return content


class MainView(Container):
    """Center pane with banner and state-driven content."""

    def compose(self) -> ComposeResult:
        yield Static(id="banner")
        with Container(id="content"):
            yield Static(id="default-content")
            with Container(id="quiz-detail-layout"):
                with Container(id="quiz-detail-main"):
                    with Container(id="quiz-detail-left"):
                        yield Static(id="quiz-detail-question")
                        with Container(id="quiz-detail-options-row"):
                            yield Static(id="quiz-detail-options")
                            yield Static(id="quiz-detail-counter")
                        yield Static(id="quiz-detail-explanation")
                    yield Static(id="quiz-detail-right")
                yield ThickProgressBar(id="quiz-progress")
            with Container(id="quiz-layout"):
                with Container(id="quiz-left"):
                    yield Static(id="quiz-options")
                    with Container(id="quiz-description-layout"):
                        yield Static(id="quiz-description")
                        yield Static(id="quiz-best-score")
                yield Static(id="quiz-logo")
            with Container(id="architecture-layout"):
                with Container(id="architecture-left"):
                    with Horizontal(id="architecture-top"):
                        yield Static(id="architecture-options")
                        yield Static(id="architecture-menu-art")
                    yield Static(id="architecture-role")
                    yield Static(id="architecture-info")
                yield ArchitectureDiagram(id="architecture-visualization")


def render_screen(state: AppState, renderer: Renderer, cluster: Cluster):
    if state.current_screen == Screen.HOME:
        return render_home_screen(state)
    if state.current_screen == Screen.ARCHITECTURE_MENU:
        return render_architecture_menu(state.selected_menu_index)
    if state.current_screen == Screen.COMPONENT_DETAIL:
        return render_component_detail(state, renderer, cluster)
    if state.current_screen == Screen.ARCHITECTURE_WALKTHROUGH:
        return render_architecture_walkthrough(state, renderer, cluster)
    if state.current_screen == Screen.WALKTHROUGH:
        return render_walkthrough_screen(state)
    if state.current_screen == Screen.QUIZ_DETAIL:
        return render_quiz_detail_screen(state)
    if state.current_screen == Screen.SIMULATION:
        return render_simulation_screen()
    if state.current_screen == Screen.SCENARIOS:
        return render_scenarios_screen()
    if state.current_screen == Screen.HELP:
        return render_help_screen()
    return "Exiting KuberSim..."


def render_home_screen(state: AppState):
    return render_home_content(state.selected_menu_index)


def render_home_content(selected_index: int) -> Text:
    """Home screen copy lives here so it can evolve independently of the banner."""

    content = Text()
    content.append(f"{HOME_INTRO_TITLE}\n", style="bold #b6e6ff")
    content.append("\n")
    content.append(f"{HOME_INTRO_PARAGRAPH}\n", style="#8fd3ff")
    content.append("\n")
    content.append(f"{HOME_GUIDE_TITLE}\n", style="bold #b6e6ff")
    content.append("\n")
    for item in HOME_GUIDE_ITEMS:
        content.append(f"- {item}\n", style="#8fd3ff")
    content.append("\n")
    content.append("────────────────────────────────────────\n", style="#5ea9dc")
    content.append("\n")
    content.append("Main Menu\n", style="bold #b6e6ff")
    content.append("\n")
    content.append(render_architecture_menu_items(HOME_MENU_OPTIONS, selected_index))
    content.append("\n\n")
    content.append(
        "Use Up/Down to move and Enter to open the selected section.",
        style="italic #5ea9dc",
    )
    return content


def get_menu_items_for_screen(screen: Screen) -> list[str] | None:
    """Central menu registry for screens that use arrow navigation."""

    if screen == Screen.HOME:
        return HOME_MENU_OPTIONS
    if screen == Screen.ARCHITECTURE_MENU:
        return ARCHITECTURE_MENU_OPTIONS
    if screen == Screen.WALKTHROUGH:
        return QUIZ_MENU_OPTIONS
    return None


def render_menu(items: list[str], selected_index: int) -> Text:
    """Reusable menu renderer with a styled active item for TUI navigation."""

    menu = Text()
    for index, label in enumerate(items):
        prefix = f"[{index + 1}] "
        if index == selected_index:
            menu.append(f"{prefix}{label}", style="bold #000000 on #8fd3ff")
        else:
            menu.append(f"{prefix}{label}", style="#8fd3ff")
        if index < len(items) - 1:
            menu.append("\n")
    return menu


def render_architecture_menu_items(items: list[str], selected_index: int) -> Text:
    """Architecture menu variant without numeric prefixes and with capped labels."""

    menu = Text(justify="center")
    for index, label in enumerate(items):
        capped_label = label.upper()
        if index == selected_index:
            menu.append(capped_label, style="bold #000000 on #8fd3ff")
        else:
            menu.append(capped_label, style="bold #8fd3ff")
        if index < len(items) - 1:
            menu.append("\n")
    return menu


def render_quiz_answer_menu(
    question: QuizQuestion,
    selected_index: int,
    selected_choice: str | None,
    feedback: str | None,
) -> Text:
    menu = Text()
    option_labels = ["A", "B", "C", "D"]

    for index, option_text in enumerate(question.options):
        label = f"{option_labels[index]}. {option_text}"
        style = "bold #8fd3ff"

        if feedback is None:
            if index == selected_index:
                style = "bold #000000 on #8fd3ff"
        else:
            if option_text == question.correct_answer:
                style = "bold #7ee787"
            elif option_text == selected_choice:
                style = "bold #ff7b72"

        menu.append(label, style=style)
        if index < len(question.options) - 1:
            menu.append("\n")

    return menu


def render_architecture_menu(selected_index: int) -> Text:
    return render_architecture_options_panel(selected_index)


def get_selected_architecture_option(selected_index: int) -> str:
    """Returns the currently highlighted architecture option."""

    if 0 <= selected_index < len(ARCHITECTURE_MENU_OPTIONS):
        return ARCHITECTURE_MENU_OPTIONS[selected_index]
    return ARCHITECTURE_MENU_OPTIONS[0]


def render_architecture_options_panel(selected_index: int) -> Text:
    return render_architecture_menu_items(ARCHITECTURE_MENU_OPTIONS, selected_index)


def render_quiz_options_panel(selected_index: int) -> Text:
    return render_architecture_menu_items(QUIZ_MENU_OPTIONS, selected_index)


def render_quiz_description_panel(selected_index: int) -> Text:
    selected_topic = QUIZ_MENU_OPTIONS[selected_index]
    description_points = QUIZ_TOPIC_DESCRIPTIONS.get(selected_topic, [])
    header = QUIZ_DESCRIPTION_HEADERS.get(selected_topic, selected_topic.upper())

    content = Text()
    for line in header.splitlines():
        content.append(f"{line}\n", style="bold #b6e6ff")
    content.append("\n")
    for point in description_points:
        content.append(f"- {point}\n", style="#8fd3ff")
    return content


def render_percent_panel(percent: int) -> Text:
    def normalize_glyph(rows: list[str]) -> list[str]:
        width = max(len(row) for row in rows)
        return [row.ljust(width) for row in rows]

    characters = list(f"{percent}%")
    glyph_rows = ["" for _ in range(8)]
    for character_index, character in enumerate(characters):
        glyph = normalize_glyph(PERCENT_GLYPHS.get(character, PERCENT_GLYPHS["0"]))
        separator = ""
        if character_index < len(characters) - 1:
            next_character = characters[character_index + 1]
            separator = "   " if next_character == "%" else "  "
        for index, row in enumerate(glyph):
            glyph_rows[index] += row + separator

    content = Text(justify="center")
    for index, row in enumerate(glyph_rows):
        content.append(row.rstrip(), style="bold #b6e6ff")
        if index < len(glyph_rows) - 1:
            content.append("\n")
    return content


def render_question_counter(question_number: int, total_questions: int = 25) -> Text:
    def normalize_glyph(rows: list[str]) -> list[str]:
        target_height = 5
        padded_rows = rows + [""] * (target_height - len(rows))
        width = max(len(row) for row in padded_rows)
        return [row.ljust(width) for row in padded_rows]

    glyph_rows = ["" for _ in range(5)]
    display_characters = list(f"{question_number}/{total_questions}")

    for character_index, character in enumerate(display_characters):
        glyph = normalize_glyph(
            QUESTION_COUNTER_GLYPHS.get(character, QUESTION_COUNTER_GLYPHS["0"])
        )
        joiner = " " if character_index < len(display_characters) - 1 else ""
        for index, row in enumerate(glyph):
            glyph_rows[index] += row + joiner

    content = Text()
    for index, row in enumerate(glyph_rows):
        content.append(row.rstrip(), style="bold #8fd3ff")
        if index < len(glyph_rows) - 1:
            content.append("\n")
    return content


def render_quiz_logo_panel() -> Text:
    content = Text(justify="center")
    for index, line in enumerate(QUIZ_MENU_LOGO.splitlines()):
        content.append(line, style="#5ea9dc")
        if index < len(QUIZ_MENU_LOGO.splitlines()) - 1:
            content.append("\n")
    return content


def render_architecture_menu_art_panel() -> Text:
    content = Text(justify="center")
    for index, line in enumerate(ARCHITECTURE_MENU_ART):
        content.append(line, style="#5ea9dc")
        if index < len(ARCHITECTURE_MENU_ART) - 1:
            content.append("\n")
    return content


def render_architecture_role_panel(selected_option: str) -> Text:
    content = Text()
    content.append("ROLE: ", style="bold #8fd3ff")
    content.append(
        ARCHITECTURE_ROLE_SUMMARIES.get(selected_option, "Role summary coming soon."),
        style="#8fd3ff",
    )
    return content


def render_architecture_info_panel(selected_option: str) -> Text:
    """Renders explanation text for the selected architecture option."""

    header = ARCHITECTURE_HEADERS.get(selected_option, selected_option.upper())
    centered_header = Text(justify="center")
    for line in header.splitlines():
        centered_header.append(f"{line}\n", style="bold #b6e6ff")
    explanation = Text(
        ARCHITECTURE_EXPLANATIONS.get(selected_option, "Explanation coming soon."),
        style="#8fd3ff",
    )
    return Group(
        Align.center(centered_header, vertical="top"),
        Text(""),
        explanation,
    )


def render_architecture_visualization_panel(selected_option: str) -> str:
    return selected_option


def render_component_detail(state: AppState, renderer: Renderer, cluster: Cluster) -> str:
    component = state.selected_component or "Unknown Component"
    return "\n".join(
        [
            f"Component Detail: {component}",
            "",
            "This is a placeholder detail screen.",
            "Real architecture explanations and diagrams can be plugged in here next.",
            "",
            renderer.render_cluster_summary(cluster),
            "",
            "[0] Back to architecture menu",
            "[H] Home",
        ]
    )


def render_architecture_walkthrough(
    state: AppState, renderer: Renderer, cluster: Cluster
) -> str:
    step = state.walkthrough_step or 1
    return "\n".join(
        [
            f"Architecture Walkthrough: Step {step}",
            "",
            "This is a placeholder walkthrough screen.",
            "Later, this can guide the user through the control plane and worker flow.",
            "",
            renderer.render_cluster_summary(cluster),
            "",
            "[0] Back to architecture menu",
            "[H] Home",
        ]
    )


def render_walkthrough_screen(state: AppState) -> Text:
    content = Text()
    content.append("Quiz Topics\n", style="bold #b6e6ff")
    content.append("\n")
    content.append(
        "Choose a quiz category using Up/Down. Each section can later open its own question set.\n",
        style="#8fd3ff",
    )
    content.append("\n")
    content.append(render_architecture_menu_items(QUIZ_MENU_OPTIONS, state.selected_menu_index))
    return content


def render_quiz_detail_screen(state: AppState) -> Text:
    selected_index = state.selected_quiz_topic or 0
    selected_label = QUIZ_MENU_OPTIONS[selected_index]
    questions = state.quiz_session_questions or QUIZ_QUESTIONS_BY_TOPIC.get(
        selected_index, []
    )

    if questions:
        return render_active_quiz_screen(state, selected_label, questions)

    content = Text()
    content.append(f"{selected_label}\n", style="bold #b6e6ff")
    content.append("\n")
    content.append(
        "This quiz section is selected and ready for its questions.\n",
        style="#8fd3ff",
    )
    content.append(
        "Use this screen for the topic-specific quiz flow next.\n",
        style="#8fd3ff",
    )
    content.append("\n")
    content.append("[0] Back to quiz menu\n", style="#8fd3ff")
    content.append("[H] Home", style="#8fd3ff")
    return content


def render_quiz_question_panel(
    state: AppState, selected_label: str, questions: list[QuizQuestion]
) -> Text:
    content = Text(justify="center")

    if state.quiz_completed:
        percent = round((state.quiz_correct_answers / len(questions)) * 100)
        content.append(f"{selected_label}\n", style="bold #b6e6ff")
        content.append("\n")
        content.append("Quiz Complete\n", style="bold #8fd3ff")
        content.append("\n")
        content.append(
            f"Final score: {state.quiz_correct_answers}/{len(questions)} ({percent}%)\n",
            style="#8fd3ff",
        )
        return content

    question = questions[state.quiz_question_index]
    content.append(question.prompt.upper(), style="bold #b6e6ff")
    return content


def render_quiz_counter_panel(state: AppState, questions: list[QuizQuestion]) -> Text:
    if state.quiz_completed:
        return Text()
    return render_question_counter(state.quiz_question_index + 1, len(questions))


def render_quiz_options_content(state: AppState, questions: list[QuizQuestion]) -> Text:
    content = Text()

    if state.quiz_completed:
        return content

    question = questions[state.quiz_question_index]
    content.append(
        render_quiz_answer_menu(
            question,
            state.quiz_option_index,
            state.quiz_selected_choice,
            state.quiz_feedback,
        )
    )
    return content


def render_quiz_explanation_panel(state: AppState, questions: list[QuizQuestion]) -> Text:
    content = Text()

    if state.quiz_completed or state.quiz_feedback is None:
        return content

    question = questions[state.quiz_question_index]

    if state.quiz_feedback == "correct":
        content.append("Correct\n", style="bold #7ee787")
        explanation = question.explanation or (
            f"This question's key idea is: {question.correct_answer}."
        )
        content.append(f"Explanation: {explanation}\n", style="#8fd3ff")
    elif state.quiz_feedback == "incorrect":
        content.append("Incorrect\n", style="bold #ff7b72")
        explanation = question.explanation or (
            f"This question's key idea is: {question.correct_answer}."
        )
        content.append(f"Explanation: {explanation}\n", style="#8fd3ff")
    return content


def render_quiz_empty_panel() -> Text:
    return render_quiz_logo_panel()


def render_simulation_screen() -> str:
    return "\n".join(
        [
            "Simulation",
            "",
            "This is a placeholder simulation screen.",
            "Use it later for interactive cluster behavior and scenario replay.",
            "",
            "[0] Exit",
            "[H] Home",
        ]
    )


def render_scenarios_screen() -> str:
    return "\n".join(
        [
            "Scenarios",
            "",
            "This is a placeholder scenarios screen.",
            "Use it later for guided lessons and structured challenges.",
            "",
            "[0] Exit",
            "[H] Home",
        ]
    )


def render_help_screen() -> str:
    return "\n".join(
        [
            "Help",
            "",
            "Use number keys to move through the main menu and explore KuberSim.",
            "Use the footer shortcuts to return home, go back, or quit cleanly.",
            "",
            "[0] Exit",
            "[H] Home",
        ]
    )
