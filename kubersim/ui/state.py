from dataclasses import dataclass
from enum import StrEnum


class Screen(StrEnum):
    HOME = "home"
    ARCHITECTURE_MENU = "architecture_menu"
    COMPONENT_DETAIL = "component_detail"
    ARCHITECTURE_WALKTHROUGH = "architecture_walkthrough"
    WALKTHROUGH = "walkthrough"
    SIMULATION = "simulation"
    SCENARIOS = "scenarios"
    HELP = "help"
    EXIT = "exit"


@dataclass
class AppState:
    current_screen: Screen = Screen.HOME
    selected_component: str | None = None
    walkthrough_step: int | None = None
    selected_menu_index: int = 0


def wrap_selection(current_index: int, delta: int, item_count: int) -> int:
    """Reusable wrap-around selection movement for TUI menus."""

    if item_count <= 0:
        return 0
    return (current_index + delta) % item_count


class AppStateManager:
    """Owns navigation state so rendering can stay read-only."""

    def __init__(self) -> None:
        self.state = AppState()

    def go_home(self) -> None:
        self.state.current_screen = Screen.HOME
        self.state.selected_component = None
        self.state.walkthrough_step = None
        self.state.selected_menu_index = 0

    def open_architecture_menu(self) -> None:
        self.state.current_screen = Screen.ARCHITECTURE_MENU
        self.state.selected_component = None
        self.state.walkthrough_step = None
        self.state.selected_menu_index = 0

    def open_component_detail(self, component: str) -> None:
        self.state.current_screen = Screen.COMPONENT_DETAIL
        self.state.selected_component = component
        self.state.walkthrough_step = None

    def open_architecture_walkthrough(self, step: int = 1) -> None:
        self.state.current_screen = Screen.ARCHITECTURE_WALKTHROUGH
        self.state.selected_component = None
        self.state.walkthrough_step = step

    def open_walkthrough(self, step: int = 1) -> None:
        self.state.current_screen = Screen.WALKTHROUGH
        self.state.selected_component = None
        self.state.walkthrough_step = step

    def open_simulation(self) -> None:
        self.state.current_screen = Screen.SIMULATION
        self.state.selected_component = None
        self.state.walkthrough_step = None

    def open_scenarios(self) -> None:
        self.state.current_screen = Screen.SCENARIOS
        self.state.selected_component = None
        self.state.walkthrough_step = None

    def open_help(self) -> None:
        self.state.current_screen = Screen.HELP
        self.state.selected_component = None
        self.state.walkthrough_step = None

    def back_to_architecture_menu(self) -> None:
        self.open_architecture_menu()

    def exit(self) -> None:
        self.state.current_screen = Screen.EXIT

    def move_menu_selection(self, delta: int, item_count: int) -> None:
        self.state.selected_menu_index = wrap_selection(
            self.state.selected_menu_index, delta, item_count
        )
