import random
from dataclasses import dataclass


@dataclass(frozen=True, init=False)
class QuizQuestion:
    prompt: str
    options: list[str]
    correct_answer: str
    explanation: str

    def __init__(
        self,
        prompt: str,
        options: dict[str, str] | list[str],
        correct_option: str | None = None,
        correct_answer: str | None = None,
        explanation: str = "",
    ) -> None:
        option_list = list(options.values()) if isinstance(options, dict) else list(options)
        resolved_correct_answer = correct_answer
        if resolved_correct_answer is None and correct_option is not None:
            if isinstance(options, dict):
                resolved_correct_answer = options[correct_option]
            else:
                resolved_correct_answer = correct_option

        if resolved_correct_answer is None:
            raise ValueError("QuizQuestion requires a correct answer.")

        object.__setattr__(self, "prompt", prompt)
        object.__setattr__(self, "options", option_list)
        object.__setattr__(self, "correct_answer", resolved_correct_answer)
        object.__setattr__(self, "explanation", explanation)


BASICS_QUIZ_QUESTIONS = [
    QuizQuestion(
        prompt="What is Kubernetes mainly used for?",
        options={
            "A": "Writing applications",
            "B": "Managing containerized applications",
            "C": "Designing databases",
            "D": "Creating operating systems",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is a container?",
        options={
            "A": "A full virtual machine",
            "B": "A lightweight package with app + dependencies",
            "C": "A physical server",
            "D": "A network protocol",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is a Kubernetes cluster?",
        options={
            "A": "A single container",
            "B": "A group of machines working together to run workloads",
            "C": "A database system",
            "D": "A programming framework",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is the smallest deployable unit in Kubernetes?",
        options={
            "A": "Container",
            "B": "Node",
            "C": "Pod",
            "D": "Service",
        },
        correct_option="C",
    ),
    QuizQuestion(
        prompt="What is the relationship between a pod and a container?",
        options={
            "A": "A container contains pods",
            "B": "A pod contains one or more containers",
            "C": "They are the same thing",
            "D": "Pods only run on containers",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What does desired state represent?",
        options={
            "A": "Current system condition",
            "B": "The state defined by the user configuration",
            "C": "The node health status",
            "D": "Network configuration",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="Which approach does Kubernetes primarily use?",
        options={
            "A": "Manual scripting",
            "B": "Declarative configuration",
            "C": "Random execution",
            "D": "Static deployment",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What happens when a pod fails in Kubernetes?",
        options={
            "A": "It stays failed",
            "B": "Kubernetes tries to recreate it",
            "C": "The node shuts down",
            "D": "The service deletes it permanently",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="Why are containers considered lightweight?",
        options={
            "A": "They do not use CPU",
            "B": "They share the host operating system kernel",
            "C": "They don't require memory",
            "D": "They run without dependencies",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is the main advantage of Kubernetes over running containers manually?",
        options={
            "A": "It makes containers smaller",
            "B": "It automates deployment, scaling, and management",
            "C": "It replaces Linux",
            "D": "It removes the need for networking",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What does Kubernetes manage across multiple machines?",
        options={
            "A": "Files only",
            "B": "Containerized workloads",
            "C": "User accounts",
            "D": "Network cables",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is a node in Kubernetes?",
        options={
            "A": "A container",
            "B": "A machine (physical or virtual) in the cluster",
            "C": "A database",
            "D": "A service",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is required to run a container?",
        options={
            "A": "Only a browser",
            "B": "A container runtime",
            "C": "A database",
            "D": "A scheduler",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="Why are pods used instead of running containers directly?",
        options={
            "A": "To increase disk usage",
            "B": "To group containers with shared resources",
            "C": "To replace nodes",
            "D": "To remove networking",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What happens if no desired state is defined?",
        options={
            "A": "Kubernetes guesses the configuration",
            "B": "The resource is not managed",
            "C": "The cluster shuts down",
            "D": "Pods are deleted",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is the purpose of orchestration in Kubernetes?",
        options={
            "A": "Writing code",
            "B": "Automating deployment and coordination of containers",
            "C": "Creating hardware",
            "D": "Managing users",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What does Kubernetes try to maintain at all times?",
        options={
            "A": "Maximum CPU usage",
            "B": "Desired state",
            "C": "Network speed",
            "D": "Disk usage",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What happens when you scale an application in Kubernetes?",
        options={
            "A": "Containers are deleted",
            "B": "More pods are created or removed",
            "C": "Nodes are always added",
            "D": "Services stop working",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is the benefit of using containers?",
        options={
            "A": "They require more resources",
            "B": "They ensure consistency across environments",
            "C": "They replace networking",
            "D": "They remove dependencies",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What does Kubernetes automate?",
        options={
            "A": "Writing application code",
            "B": "Deployment and management of containers",
            "C": "Hardware installation",
            "D": "Operating system updates",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What type of configuration does Kubernetes rely on?",
        options={
            "A": "Imperative only",
            "B": "Declarative",
            "C": "Binary",
            "D": "Manual",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What happens when you update the desired state?",
        options={
            "A": "Nothing changes",
            "B": "Kubernetes works to apply the new state",
            "C": "The system resets",
            "D": "Pods stop running",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is one key benefit of using Kubernetes in production?",
        options={
            "A": "It removes the need for servers",
            "B": "It improves reliability through automation",
            "C": "It eliminates containers",
            "D": "It replaces networking",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What allows Kubernetes to recover from failures automatically?",
        options={
            "A": "Manual intervention",
            "B": "Reconciliation loops",
            "C": "Static configs",
            "D": "Logging systems",
        },
        correct_option="B",
    ),
    QuizQuestion(
        prompt="What is the main idea behind Kubernetes?",
        options={
            "A": "Run one container per system",
            "B": "Automatically manage distributed containerized applications",
            "C": "Replace all infrastructure",
            "D": "Eliminate scaling",
        },
        correct_option="B",
    ),
]


ARCHITECTURE_QUIZ_QUESTIONS = [
    QuizQuestion(
        prompt="What is the primary role of the Kubernetes API server?",
        options=[
            "To act as the central communication hub for all cluster components",
            "To run containers on worker nodes",
            "To schedule pods on nodes",
            "To store logs from applications",
        ],
        correct_answer="To act as the central communication hub for all cluster components",
        explanation="The API server exposes the Kubernetes API and acts as the front end that cluster components communicate through.",
    ),
    QuizQuestion(
        prompt="Which component is responsible for assigning pods to nodes?",
        options=["Controller Manager", "Kubelet", "Scheduler", "etcd"],
        correct_answer="Scheduler",
        explanation="The scheduler watches for Pods without an assigned node and selects a suitable node for them.",
    ),
    QuizQuestion(
        prompt="What is etcd used for in Kubernetes?",
        options=[
            "Routing network traffic",
            "Storing cluster state data",
            "Running containers",
            "Managing user authentication",
        ],
        correct_answer="Storing cluster state data",
        explanation="etcd is the key-value store that holds the cluster's configuration and state data.",
    ),
    QuizQuestion(
        prompt="What happens if the scheduler is not running?",
        options=[
            "Existing pods stop immediately",
            "New pods cannot be assigned to nodes",
            "The API server shuts down",
            "etcd loses data",
        ],
        correct_answer="New pods cannot be assigned to nodes",
        explanation="Already running Pods can continue, but newly created unscheduled Pods will remain pending until the scheduler assigns them.",
    ),
    QuizQuestion(
        prompt="Which component ensures the system matches the desired state?",
        options=[
            "Controller Manager",
            "Scheduler",
            "Kube-proxy",
            "Container runtime",
        ],
        correct_answer="Controller Manager",
        explanation="The controller manager runs control loops that watch cluster state and work to move actual state toward desired state.",
    ),
    QuizQuestion(
        prompt="What is the control plane in Kubernetes?",
        options=[
            "The set of components managing the cluster",
            "All worker nodes",
            "The container runtime system",
            "A network routing layer",
        ],
        correct_answer="The set of components managing the cluster",
        explanation="The control plane contains the components that make cluster-wide decisions and manage the overall state of the cluster.",
    ),
    QuizQuestion(
        prompt="Which component communicates directly with etcd?",
        options=["API Server", "Scheduler", "Kubelet", "Kube-proxy"],
        correct_answer="API Server",
        explanation="The API server is the control plane component that exposes the API and serves as the main path to stored cluster state.",
    ),
    QuizQuestion(
        prompt="Why is the API server considered critical?",
        options=[
            "It runs all containers",
            "All cluster communication goes through it",
            "It replaces etcd",
            "It manages networking directly",
        ],
        correct_answer="All cluster communication goes through it",
        explanation="Cluster components and users interact with Kubernetes through the API server, so it is central to cluster operation.",
    ),
    QuizQuestion(
        prompt="What does the scheduler base its decisions on?",
        options=[
            "Node availability and resource requirements",
            "User input only",
            "Network latency only",
            "Container image size",
        ],
        correct_answer="Node availability and resource requirements",
        explanation="The scheduler considers available resources and scheduling constraints when selecting a node.",
    ),
    QuizQuestion(
        prompt="What happens if etcd data is lost?",
        options=[
            "Only logs are affected",
            "The entire cluster state may be lost",
            "Pods continue unaffected permanently",
            "Only networking fails",
        ],
        correct_answer="The entire cluster state may be lost",
        explanation="Because etcd stores cluster state, losing its data can mean losing the cluster's authoritative configuration and state.",
    ),
    QuizQuestion(
        prompt="Which component runs on worker nodes and ensures pods are running?",
        options=["Kubelet", "Scheduler", "Controller Manager", "API Server"],
        correct_answer="Kubelet",
        explanation="The kubelet is the primary node agent and ensures the containers described in PodSpecs are running and healthy.",
    ),
    QuizQuestion(
        prompt="What is the role of kube-proxy?",
        options=[
            "To route network traffic to the correct pods",
            "To store cluster state",
            "To schedule pods",
            "To manage containers",
        ],
        correct_answer="To route network traffic to the correct pods",
        explanation="kube-proxy provides network proxying behavior so Services can direct traffic to the right backends.",
    ),
    QuizQuestion(
        prompt="Which component actually starts containers on a node?",
        options=[
            "Container runtime",
            "API Server",
            "Scheduler",
            "Controller Manager",
        ],
        correct_answer="Container runtime",
        explanation="The container runtime is the node component responsible for running containers.",
    ),
    QuizQuestion(
        prompt="What is the relationship between the control plane and worker nodes?",
        options=[
            "Control plane manages worker nodes",
            "Worker nodes manage control plane",
            "They are independent",
            "They do not communicate",
        ],
        correct_answer="Control plane manages worker nodes",
        explanation="The control plane manages worker nodes and the Pods running on them.",
    ),
    QuizQuestion(
        prompt="What is the purpose of reconciliation loops?",
        options=[
            "Continuously ensure actual state matches desired state",
            "Store logs",
            "Run containers",
            "Handle networking",
        ],
        correct_answer="Continuously ensure actual state matches desired state",
        explanation="Controllers run non-terminating control loops that compare current state with desired state and make corrective changes.",
    ),
    QuizQuestion(
        prompt="Which component monitors cluster state and triggers actions?",
        options=["Controller Manager", "Kubelet", "Scheduler", "Kube-proxy"],
        correct_answer="Controller Manager",
        explanation="Controllers watch shared cluster state and trigger actions when resources drift from the expected state.",
    ),
    QuizQuestion(
        prompt="What happens if a node fails?",
        options=[
            "Pods are rescheduled to other nodes",
            "The entire cluster stops",
            "API server shuts down",
            "etcd deletes data",
        ],
        correct_answer="Pods are rescheduled to other nodes",
        explanation="If a node becomes unavailable, Kubernetes can replace affected workloads by scheduling new Pods on healthy nodes.",
    ),
    QuizQuestion(
        prompt="What does the kubelet communicate with?",
        options=["API Server", "etcd directly", "Scheduler only", "Kube-proxy only"],
        correct_answer="API Server",
        explanation="The kubelet registers the node and works primarily through the API server rather than talking directly to etcd.",
    ),
    QuizQuestion(
        prompt="Which component is responsible for maintaining replicas?",
        options=[
            "Controller Manager",
            "Scheduler",
            "Kube-proxy",
            "Container runtime",
        ],
        correct_answer="Controller Manager",
        explanation="Replication-related controllers are part of the controller manager and work to keep the requested number of Pods running.",
    ),
    QuizQuestion(
        prompt="What is the main job of worker nodes?",
        options=[
            "Run application workloads",
            "Store cluster state",
            "Schedule pods",
            "Manage API requests",
        ],
        correct_answer="Run application workloads",
        explanation="Worker nodes host Pods, which are the units that run the application's workload.",
    ),
    QuizQuestion(
        prompt="Which component decides WHERE a pod runs?",
        options=["Scheduler", "Kubelet", "Controller Manager", "API Server"],
        correct_answer="Scheduler",
        explanation="The scheduler is the component that chooses the most suitable node for an unscheduled Pod.",
    ),
    QuizQuestion(
        prompt="Which component ensures containers are actually running?",
        options=["Kubelet", "Scheduler", "API Server", "etcd"],
        correct_answer="Kubelet",
        explanation="The kubelet ensures the containers defined for Pods on its node are running and healthy.",
    ),
    QuizQuestion(
        prompt="What is the role of the container runtime interface (CRI)?",
        options=[
            "Interface between Kubernetes and container runtime",
            "Network routing system",
            "Storage system",
            "Scheduling mechanism",
        ],
        correct_answer="Interface between Kubernetes and container runtime",
        explanation="CRI is the interface Kubernetes uses to interact with the container runtime on a node.",
    ),
    QuizQuestion(
        prompt="Why is Kubernetes architecture considered distributed?",
        options=[
            "Components run across multiple machines",
            "It runs on a single server",
            "It only uses one node",
            "It does not use networking",
        ],
        correct_answer="Components run across multiple machines",
        explanation="A Kubernetes cluster is made up of control plane and worker components that are typically spread across multiple machines.",
    ),
    QuizQuestion(
        prompt="What ensures high availability in Kubernetes architecture?",
        options=[
            "Redundant control plane components",
            "Single node setup",
            "Manual intervention",
            "Static configuration",
        ],
        correct_answer="Redundant control plane components",
        explanation="Production clusters usually run control plane components across multiple machines to improve fault tolerance and availability.",
    ),
]


QUIZ_QUESTIONS_BY_TOPIC = {
    0: BASICS_QUIZ_QUESTIONS,
    1: ARCHITECTURE_QUIZ_QUESTIONS,
}


def prepare_shuffled_questions(topic_index: int) -> list[QuizQuestion]:
    """Returns a shuffled runtime copy of the question bank for one quiz topic."""

    questions = QUIZ_QUESTIONS_BY_TOPIC.get(topic_index, [])
    shuffled_questions = random.sample(questions, k=len(questions))
    prepared_questions: list[QuizQuestion] = []

    for question in shuffled_questions:
        shuffled_options = list(question.options)
        random.shuffle(shuffled_options)
        prepared_questions.append(
            QuizQuestion(
                prompt=question.prompt,
                options=shuffled_options,
                correct_answer=question.correct_answer,
                explanation=question.explanation,
            )
        )

    return prepared_questions
