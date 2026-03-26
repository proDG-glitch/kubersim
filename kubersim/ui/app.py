from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Container
from textual.events import Key
from textual.widgets import Footer, Header, Static

from kubersim.models.cluster import Cluster
from kubersim.ui.headers import HeaderRenderer
from kubersim.ui.renderer import Renderer
from kubersim.ui.state import AppStateManager, Screen
from kubersim.ui.views import (
    ARCHITECTURE_COMPONENTS,
    ARCHITECTURE_MENU_OPTIONS,
    HOME_MENU_OPTIONS,
    MainView,
    get_selected_architecture_option,
    get_menu_items_for_screen,
    render_architecture_info_panel,
    render_architecture_options_panel,
    render_architecture_visualization_panel,
    render_screen,
)


class KuberSimApp(App[None]):
    """Full-screen TUI app with a small state machine for navigation."""

    CSS = """
    Screen {
        layout: vertical;
        background: #09111b;
        color: #8fd3ff;
    }

    Header {
        dock: top;
    }

    MainView {
        height: 1fr;
        padding: 0 1;
    }

    #banner {
        height: auto;
        margin: 0;
        content-align: center middle;
        color: #b6e6ff;
        border: round #4f98c9;
        padding: 0 1;
    }

    #content {
        height: 1fr;
    }

    #default-content {
        height: 1fr;
        color: #8fd3ff;
        border: round #5ea9dc;
        padding: 1 2;
        overflow: auto;
    }

    #architecture-layout {
        display: none;
        height: 1fr;
        layout: horizontal;
    }

    #architecture-left {
        width: 1fr;
        height: 1fr;
        layout: vertical;
    }

    #architecture-options,
    #architecture-info,
    #architecture-visualization {
        border: round #5ea9dc;
        padding: 1 2;
        color: #8fd3ff;
        overflow: auto;
    }

    #architecture-options,
    #architecture-info {
        height: 1fr;
    }

    #architecture-visualization {
        width: 1fr;
        height: 1fr;
        margin-left: 1;
    }

    Footer {
        dock: bottom;
        color: #8fd3ff;
    }
    """

    BINDINGS = [
        Binding("q", "request_exit", "Quit"),
        Binding("h", "go_home", "Home"),
        Binding("b", "go_back", "Back"),
    ]

    def __init__(self, cluster: Cluster, renderer: Renderer) -> None:
        super().__init__()
        self.cluster = cluster
        self.renderer = renderer
        self.state_manager = AppStateManager()
        self.header_renderer = HeaderRenderer()

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        yield MainView()
        yield Footer()

    def on_mount(self) -> None:
        # Textual uses an alternate screen buffer, so redraws stay clean and the cursor is restored on exit.
        self.title = "KuberSim"
        self.sub_title = "Interactive Kubernetes Learning Simulator"
        self._refresh_view()

    def action_go_home(self) -> None:
        self.state_manager.go_home()
        self._refresh_view()

    def action_go_back(self) -> None:
        current = self.state_manager.state.current_screen
        if current in {Screen.COMPONENT_DETAIL, Screen.ARCHITECTURE_WALKTHROUGH}:
            self.state_manager.back_to_architecture_menu()
        elif current in {
            Screen.ARCHITECTURE_MENU,
            Screen.WALKTHROUGH,
            Screen.SIMULATION,
            Screen.SCENARIOS,
            Screen.HELP,
        }:
            self.state_manager.go_home()
        self._refresh_view()

    def action_request_exit(self) -> None:
        self.state_manager.exit()
        self.exit()

    def on_key(self, event: Key) -> None:
        self._handle_navigation_key(event.key)

    def _handle_navigation_key(self, key: str) -> None:
        current = self.state_manager.state.current_screen

        menu_items = get_menu_items_for_screen(current)

        if menu_items and key == "up":
            self.state_manager.move_menu_selection(-1, len(menu_items))
        elif menu_items and key == "down":
            self.state_manager.move_menu_selection(1, len(menu_items))
        elif current == Screen.HOME and key == "enter":
            self._activate_home_menu_selection()
            return
        elif current == Screen.ARCHITECTURE_MENU and key == "enter":
            self._activate_architecture_menu_selection()
            return
        elif current == Screen.ARCHITECTURE_MENU and key in ARCHITECTURE_COMPONENTS:
            self.state_manager.open_component_detail(ARCHITECTURE_COMPONENTS[key])
        elif current == Screen.ARCHITECTURE_MENU and key == "0":
            self.state_manager.go_home()
        elif current in {
            Screen.COMPONENT_DETAIL,
            Screen.ARCHITECTURE_WALKTHROUGH,
        } and key == "0":
            self.state_manager.back_to_architecture_menu()
        elif current in {Screen.WALKTHROUGH, Screen.SIMULATION, Screen.SCENARIOS, Screen.HELP} and key == "0":
            self.state_manager.exit()
            self.exit()
            return
        elif current != Screen.HOME and key.lower() == "h":
            self.state_manager.go_home()
        else:
            return

        self._refresh_view()

    def _activate_home_menu_selection(self) -> None:
        """Maps the highlighted home menu item to its existing screen transition."""

        selected_index = self.state_manager.state.selected_menu_index

        if selected_index == 0:
            self.state_manager.open_architecture_menu()
        elif selected_index == 1:
            self.state_manager.open_walkthrough(step=1)
        elif selected_index == 2:
            self.state_manager.open_simulation()
        elif selected_index == 3:
            self.state_manager.open_scenarios()
        elif selected_index == 4:
            self.state_manager.open_help()
        elif selected_index == 5:
            self.state_manager.exit()
            self.exit()
            return

        self._refresh_view()

    def _activate_architecture_menu_selection(self) -> None:
        """Reuses the same highlighted-menu flow for the architecture screen."""

        selected_index = self.state_manager.state.selected_menu_index
        selected_label = ARCHITECTURE_MENU_OPTIONS[selected_index]

        if selected_label in ARCHITECTURE_COMPONENTS.values():
            self.state_manager.open_component_detail(selected_label)
        else:
            return

        self._refresh_view()

    def _refresh_view(self) -> None:
        state = self.state_manager.state
        banner = self.query_one("#banner", Static)
        default_content = self.query_one("#default-content", Static)
        architecture_layout = self.query_one("#architecture-layout", Container)
        banner.update(self.header_renderer.render_for_state(state))

        if state.current_screen == Screen.ARCHITECTURE_MENU:
            selected_option = get_selected_architecture_option(state.selected_menu_index)
            self.query_one("#architecture-options", Static).update(
                render_architecture_options_panel(state.selected_menu_index)
            )
            self.query_one("#architecture-info", Static).update(
                render_architecture_info_panel(selected_option)
            )
            self.query_one("#architecture-visualization", Static).update(
                render_architecture_visualization_panel(selected_option)
            )
            default_content.display = False
            architecture_layout.display = True
            default_content.update("")
            return

        architecture_layout.display = False
        default_content.display = True
        default_content.update(render_screen(state, self.renderer, self.cluster))
