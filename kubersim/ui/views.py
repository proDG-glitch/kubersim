from textual.app import ComposeResult
from textual.containers import Container
from textual.widgets import Static
from rich.align import Align
from rich.text import Text

from kubersim.data.text_content import (
    HOME_GUIDE_ITEMS,
    HOME_GUIDE_TITLE,
    HOME_INTRO_PARAGRAPH,
    HOME_INTRO_TITLE,
)
from kubersim.models.cluster import Cluster
from kubersim.ui.renderer import Renderer
from kubersim.ui.state import AppState, Screen

ARCHITECTURE_COMPONENTS = {
    "1": "API Server",
    "2": "Scheduler",
    "3": "Controller Manager",
    "4": "Worker Node",
    "5": "Pod",
}

HOME_MENU_OPTIONS = [
    "Architecture Explorer",
    "Walkthrough",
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
]

ARCHITECTURE_VISUAL_HEADERS = {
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
}


class MainView(Container):
    """Center pane with banner and state-driven content."""

    def compose(self) -> ComposeResult:
        yield Static(id="banner")
        with Container(id="content"):
            yield Static(id="default-content")
            with Container(id="architecture-layout"):
                with Container(id="architecture-left"):
                    yield Static(id="architecture-options")
                    yield Static(id="architecture-info")
                yield Static(id="architecture-visualization")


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
    content.append(render_menu(HOME_MENU_OPTIONS, selected_index))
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

    menu = Text()
    for index, label in enumerate(items):
        capped_label = label.upper()
        if index == selected_index:
            menu.append(capped_label, style="bold #000000 on #8fd3ff")
        else:
            menu.append(capped_label, style="#8fd3ff")
        if index < len(items) - 1:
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
    content = Text()
    content.append("Architecture Options\n", style="bold #b6e6ff")
    content.append("\n")
    content.append(
        "Inspect a Kubernetes component.\n",
        style="#8fd3ff",
    )
    content.append("\n")
    content.append(render_architecture_menu_items(ARCHITECTURE_MENU_OPTIONS, selected_index))
    content.append("\n\n")
    content.append(
        "Use Up/Down to move and Enter to open the selected section.",
        style="italic #5ea9dc",
    )
    return content


def render_architecture_info_panel(selected_option: str) -> Text:
    """Placeholder hook for per-option descriptive copy in the lower-left panel."""

    content = Text()
    content.append("Selected Option Info\n", style="bold #b6e6ff")
    content.append("\n")
    content.append(f"Current selection: {selected_option}\n", style="bold #8fd3ff")
    content.append("\n")
    content.append(
        "Add custom descriptive text for the selected architecture option here.\n",
        style="#8fd3ff",
    )
    content.append(
        "This panel is intended for summaries, learning notes, or component details.",
        style="italic #5ea9dc",
    )
    return content


def render_architecture_visualization_panel(selected_option: str):
    """Shows the selected component's ASCII title centered at the top of the right panel."""

    ascii_header = ARCHITECTURE_VISUAL_HEADERS.get(selected_option, selected_option.upper())
    visual = Text(ascii_header, style="bold #b6e6ff", justify="center")
    return Align.center(visual, vertical="top")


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


def render_walkthrough_screen(state: AppState) -> str:
    step = state.walkthrough_step or 1
    return "\n".join(
        [
            f"Walkthrough: Step {step}",
            "",
            "This is a top-level walkthrough placeholder screen.",
            "Use it to guide users through requests, scheduling, and control flow.",
            "",
            "[0] Exit",
            "[H] Home",
        ]
    )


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
