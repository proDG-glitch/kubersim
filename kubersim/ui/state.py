from dataclasses import dataclass, field
from enum import StrEnum

from kubersim.data.quiz_content import QuizQuestion, prepare_shuffled_questions
from kubersim.data.score_persistence import load_scores, update_best_score


class Screen(StrEnum):
    HOME = "home"
    ARCHITECTURE_MENU = "architecture_menu"
    COMPONENT_DETAIL = "component_detail"
    ARCHITECTURE_WALKTHROUGH = "architecture_walkthrough"
    WALKTHROUGH = "walkthrough"
    QUIZ_DETAIL = "quiz_detail"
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
    selected_quiz_topic: int | None = None
    quiz_session_questions: list[QuizQuestion] = field(default_factory=list)
    quiz_question_index: int = 0
    quiz_option_index: int = 0
    quiz_correct_answers: int = 0
    quiz_selected_choice: str | None = None
    quiz_feedback: str | None = None
    quiz_completed: bool = False
    quiz_topic_scores: dict[int, int] = field(default_factory=dict)


def wrap_selection(current_index: int, delta: int, item_count: int) -> int:
    """Reusable wrap-around selection movement for TUI menus."""

    if item_count <= 0:
        return 0
    return (current_index + delta) % item_count


class AppStateManager:
    """Owns navigation state so rendering can stay read-only."""

    def __init__(self) -> None:
        self.state = AppState()
        self.state.quiz_topic_scores = load_scores()

    def _reset_quiz_progress(self) -> None:
        self.state.quiz_session_questions = []
        self.state.quiz_question_index = 0
        self.state.quiz_option_index = 0
        self.state.quiz_correct_answers = 0
        self.state.quiz_selected_choice = None
        self.state.quiz_feedback = None
        self.state.quiz_completed = False

    def go_home(self) -> None:
        self.state.current_screen = Screen.HOME
        self.state.selected_component = None
        self.state.walkthrough_step = None
        self.state.selected_menu_index = 0
        self.state.selected_quiz_topic = None
        self._reset_quiz_progress()

    def open_architecture_menu(self) -> None:
        self.state.current_screen = Screen.ARCHITECTURE_MENU
        self.state.selected_component = None
        self.state.walkthrough_step = None
        self.state.selected_menu_index = 0
        self.state.selected_quiz_topic = None
        self._reset_quiz_progress()

    def open_component_detail(self, component: str) -> None:
        self.state.current_screen = Screen.COMPONENT_DETAIL
        self.state.selected_component = component
        self.state.walkthrough_step = None
        self.state.selected_quiz_topic = None
        self._reset_quiz_progress()

    def open_architecture_walkthrough(self, step: int = 1) -> None:
        self.state.current_screen = Screen.ARCHITECTURE_WALKTHROUGH
        self.state.selected_component = None
        self.state.walkthrough_step = step
        self.state.selected_quiz_topic = None
        self._reset_quiz_progress()

    def open_walkthrough(self, step: int = 1) -> None:
        self.state.current_screen = Screen.WALKTHROUGH
        self.state.selected_component = None
        self.state.walkthrough_step = step
        self.state.selected_menu_index = 0
        self.state.selected_quiz_topic = None
        self._reset_quiz_progress()

    def open_quiz_topic(self) -> None:
        self.state.current_screen = Screen.QUIZ_DETAIL
        self.state.selected_quiz_topic = self.state.selected_menu_index
        self._reset_quiz_progress()
        self.state.quiz_session_questions = prepare_shuffled_questions(
            self.state.selected_menu_index
        )

    def back_to_quiz_menu(self) -> None:
        self.state.current_screen = Screen.WALKTHROUGH
        self._reset_quiz_progress()

    def open_simulation(self) -> None:
        self.state.current_screen = Screen.SIMULATION
        self.state.selected_component = None
        self.state.walkthrough_step = None
        self.state.selected_quiz_topic = None
        self._reset_quiz_progress()

    def open_scenarios(self) -> None:
        self.state.current_screen = Screen.SCENARIOS
        self.state.selected_component = None
        self.state.walkthrough_step = None
        self.state.selected_quiz_topic = None
        self._reset_quiz_progress()

    def open_help(self) -> None:
        self.state.current_screen = Screen.HELP
        self.state.selected_component = None
        self.state.walkthrough_step = None
        self.state.selected_quiz_topic = None
        self._reset_quiz_progress()

    def back_to_architecture_menu(self) -> None:
        self.open_architecture_menu()

    def exit(self) -> None:
        self.state.current_screen = Screen.EXIT

    def move_menu_selection(self, delta: int, item_count: int) -> None:
        self.state.selected_menu_index = wrap_selection(
            self.state.selected_menu_index, delta, item_count
        )

    def submit_quiz_answer(self, choice: str, correct_choice: str) -> None:
        if self.state.quiz_completed or self.state.quiz_feedback is not None:
            return

        self.state.quiz_selected_choice = choice
        if choice == correct_choice:
            self.state.quiz_correct_answers += 1
            self.state.quiz_feedback = "correct"
        else:
            self.state.quiz_feedback = "incorrect"

    def move_quiz_option_selection(self, delta: int, option_count: int) -> None:
        if self.state.quiz_completed or self.state.quiz_feedback is not None:
            return

        self.state.quiz_option_index = wrap_selection(
            self.state.quiz_option_index, delta, option_count
        )

    def advance_quiz_question(self, total_questions: int) -> None:
        if self.state.quiz_feedback is None or self.state.selected_quiz_topic is None:
            return

        if self.state.quiz_question_index >= total_questions - 1:
            self.state.quiz_completed = True
            self.state.quiz_feedback = None
            self.state.quiz_selected_choice = None
            percent = round((self.state.quiz_correct_answers / total_questions) * 100)
            best_score = update_best_score(self.state.selected_quiz_topic, percent)
            self.state.quiz_topic_scores[self.state.selected_quiz_topic] = best_score
            return

        self.state.quiz_question_index += 1
        self.state.quiz_option_index = 0
        self.state.quiz_feedback = None
        self.state.quiz_selected_choice = None
