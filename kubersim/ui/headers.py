from kubersim.data.text_content import COMPONENT_HEADERS, HOME_HERO, SCREEN_HEADERS
from kubersim.ui.state import AppState, Screen

SCREEN_HEADER_KEYS = {
    Screen.ARCHITECTURE_MENU: "architecture",
    Screen.ARCHITECTURE_WALKTHROUGH: "walkthrough",
    Screen.WALKTHROUGH: "quiz",
    Screen.SIMULATION: "simulation",
    Screen.SCENARIOS: "scenarios",
    Screen.HELP: "help",
}

QUIZ_HEADER_KEYS = {
    0: "quiz_header_basics",
    1: "quiz_header_architecture",
    2: "quiz_header_pods_workloads",
    3: "quiz_header_networking",
    4: "quiz_header_configuration",
    5: "quiz_header_node_components",
    6: "quiz_header_scaling",
}

COMPONENT_HEADER_KEYS = {
    "API Server": "api_server",
    "Scheduler": "scheduler",
    "Controller Manager": "controllers",
    "Worker Node": "worker_nodes",
    "Pod": "pods",
    "Nodes": "nodes",
    "Controller": "controller",
    "Services": "services",
    "Deployments": "deployments",
}


def get_header_key(state: AppState) -> str:
    if state.current_screen == Screen.HOME:
        return "home_hero"
    if state.current_screen == Screen.QUIZ_DETAIL:
        return QUIZ_HEADER_KEYS.get(state.selected_quiz_topic, "quiz")
    if state.current_screen == Screen.COMPONENT_DETAIL and state.selected_component:
        return COMPONENT_HEADER_KEYS.get(state.selected_component, "architecture")
    return SCREEN_HEADER_KEYS.get(state.current_screen, "architecture")


class HeaderRenderer:
    """Picks the correct header content from state so UI layout can stay unchanged."""

    def render_for_state(self, state: AppState) -> str:
        header_key = get_header_key(state)
        if header_key == "home_hero":
            return self.render_home_hero()
        return self.render_context_header(header_key)

    def render_home_hero(self) -> str:
        return HOME_HERO

    def render_context_header(self, header_key: str) -> str:
        return COMPONENT_HEADERS.get(header_key) or SCREEN_HEADERS.get(header_key) or header_key
