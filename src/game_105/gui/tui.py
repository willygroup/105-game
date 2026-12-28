from dataclasses import dataclass, field
from enum import Enum

from pyfiglet import Figlet
from rich.text import Text
from textual.app import App, ComposeResult
from textual.containers import Grid
from textual.widgets import Button, Static

from game_105.game_controller import GameController
from game_105.gui.sounds import Sounds


def render_figlet(text: str, font_name: str = "small") -> Text:
    """Render text as bold ASCII art using pyfiglet."""
    if not text:
        return Text("")
    rendered = Figlet(font=font_name, width=80).renderText(text).rstrip("\n")
    return Text(rendered, style="bold")


class GameStatus(Enum):
    """Finite state machine states for a game session."""

    IDLE = 0
    GAMING = 1
    BUSTED = 2
    WIN = 3


@dataclass
class BoardWidgets:
    """Container for all interactive and display widgets on the game board."""

    extracted_display: Static = field(
        default_factory=lambda: Static(render_figlet("-"), classes="cell display")
    )
    total_display: Static = field(
        default_factory=lambda: Static(render_figlet("0"), classes="cell display")
    )
    slot_buttons: list[Button] = field(
        default_factory=lambda: [
            Button(render_figlet("0"), id=f"slot_{idx}", classes="cell slot-btn")
            for idx in range(5)
        ]
    )
    debug_real_displays: list[Static] = field(
        default_factory=lambda: [
            Static(render_figlet("0", font_name="mini"), classes="cell debug-cell")
            for _ in range(5)
        ]
    )
    debug_cards_displays: list[Static] = field(
        default_factory=lambda: [Static("0", classes="cell debug-cell") for _ in range(5)]
    )
    start_btn: Button = field(
        default_factory=lambda: Button("START", id="start_btn", classes="cell")
    )
    cash_btn: Button = field(default_factory=lambda: Button("", id="cash_btn", classes="cell"))


class GameApp(App[None]):
    """Textual TUI application for the 105 Premium d'Oro slot machine."""

    CSS = """
    Screen {
        align: center middle;
        background: #1a1a1a;
    }

    #board {
        grid-size: 5 3;
        grid-gutter: 1 1;
        width: 104;
        height: 29;
        align: center middle;
    }

    #board.debug {
        grid-size: 5 5;
        height: 39;
    }

    .cell {
        width: 100%;
        height: 100%;
        content-align: center middle;
        text-align: center;
        border: tall #444444;
    }

    .spacer {
        background: #333333;
        color: #ffffff;
        border: none;
    }

    .display {
        background: #a5a5a5;
        color: #000000;
        text-style: bold;
    }

    .slot-btn {
        background: #ff9f07;
        color: #ffffff;
        text-style: bold;
    }

    .slot-btn.flashing {
        background: #ff5500;
        color: #ffff00;
    }

    .debug-cell {
        background: #ff8000;
        color: #000000;
        text-style: bold;
    }

    #start_btn {
        background: #00c853;
        color: #000000;
        text-style: bold;
    }

    #cash_btn {
        background: #a5a5a5;
        color: #000000;
        text-style: bold;
    }

    #cash_btn.ready {
        background: #ffd600;
        color: #000000;
    }
    """

    def __init__(
        self,
        controller: GameController,
        debug_mode: bool = False,
        sound_enabled: bool = True,
    ) -> None:
        super().__init__()
        self.controller: GameController = controller
        self.debug_mode: bool = debug_mode
        self.sounds: Sounds = Sounds(enabled=sound_enabled)
        self.status: GameStatus = GameStatus.IDLE
        self.extracted_value: tuple[str, int] = ("-", 0)
        self.widgets: BoardWidgets = BoardWidgets()

    def compose(self) -> ComposeResult:
        board_classes = "debug" if self.debug_mode else ""
        with Grid(id="board", classes=board_classes):
            yield self.widgets.extracted_display
            yield Static("", classes="cell spacer")
            yield Static("", classes="cell spacer")
            yield Static("", classes="cell spacer")
            yield self.widgets.total_display

            yield from self.widgets.slot_buttons

            if self.debug_mode:
                yield from self.widgets.debug_real_displays
                yield from self.widgets.debug_cards_displays

            yield self.widgets.start_btn
            yield Static("", classes="cell spacer")
            yield Static("", classes="cell spacer")
            yield Static("", classes="cell spacer")
            yield self.widgets.cash_btn

    def draw_a_card(self) -> None:
        self.extracted_value = self.controller.draw_a_card()
        self.widgets.extracted_display.update(render_figlet(self.extracted_value[0]))
        self.sounds.play_draw_card()

    def update_total(self) -> None:
        self.widgets.total_display.update(render_figlet(str(self.controller.get_total())))

    def update_slot(self, slot_id: int, card_value: int) -> bool:
        busted = self.controller.add_card_to_slot(slot_id, card_value)
        (
            shown_value,
            real_value,
            cards_no,
            is_flashing,
            is_busted,
        ) = self.controller.get_slot_values(slot_id)

        slot_btn = self.widgets.slot_buttons[slot_id]
        if is_flashing:
            slot_btn.add_class("flashing")
            label_text = f"{shown_value}*"
        else:
            slot_btn.remove_class("flashing")
            label_text = str(shown_value)

        slot_btn.label = render_figlet(label_text)
        if self.debug_mode:
            self.widgets.debug_real_displays[slot_id].update(
                render_figlet(str(real_value), font_name="mini")
            )
            self.widgets.debug_cards_displays[slot_id].update(str(cards_no))

        return busted or is_busted

    def write_on_slots(self, text: str) -> None:
        for idx, char in enumerate(text[:5]):
            self.widgets.slot_buttons[idx].remove_class("flashing")
            self.widgets.slot_buttons[idx].label = render_figlet(char)

    def write_on_debug_slots(self, text: str) -> None:
        if not self.debug_mode:
            return
        for idx, char in enumerate(text[:5]):
            self.widgets.debug_real_displays[idx].update(render_figlet(char, font_name="mini"))
            self.widgets.debug_cards_displays[idx].update(char)

    def enable_start_btn(self, enabled: bool) -> None:
        self.widgets.start_btn.label = "START" if enabled else ""

    def enable_cash_btn(self, enabled: bool) -> None:
        if enabled:
            self.widgets.cash_btn.label = "CASH"
            self.widgets.cash_btn.add_class("ready")
        else:
            self.widgets.cash_btn.label = ""
            self.widgets.cash_btn.remove_class("ready")

    def handle_busted(self) -> None:
        self.status = GameStatus.BUSTED
        self.write_on_slots("BOOM!")
        self.sounds.play_loser()
        self.enable_start_btn(True)
        self.enable_cash_btn(False)

    def handle_winning(self, winnings: int) -> None:
        self.status = GameStatus.WIN
        self.write_on_slots(f"WIN{winnings:02d}")
        self.sounds.play_winner(winnings)
        self.enable_start_btn(True)
        self.enable_cash_btn(False)

    def restart_game(self) -> None:
        self.controller.restart()
        self.write_on_slots("00000")
        self.write_on_debug_slots("00000")
        self.update_total()

    def _handle_slot_click(self, slot_id: int) -> None:
        if self.status != GameStatus.GAMING:
            return

        busted = self.update_slot(slot_id, self.extracted_value[1])
        winning_value = self.controller.get_winning_value()
        if not busted and winning_value is not None:
            self.enable_cash_btn(True)

        self.update_total()

        if busted:
            self.handle_busted()
            return

        if winning_value == 10:
            self.handle_winning(winning_value)
            return

        self.draw_a_card()
        if self.controller.check_will_be_busted(self.extracted_value[1]):
            if winning_value is None:
                self.handle_busted()
            else:
                self.handle_winning(winning_value)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id or ""
        if button_id.startswith("slot_"):
            slot_id = int(button_id.split("_")[1])
            self._handle_slot_click(slot_id)
        elif button_id == "start_btn":
            if self.status == GameStatus.IDLE:
                self.status = GameStatus.GAMING
                self.enable_start_btn(False)
                self.draw_a_card()
            elif self.status in (GameStatus.BUSTED, GameStatus.WIN):
                self.restart_game()
                self.status = GameStatus.GAMING
                self.enable_start_btn(False)
                self.draw_a_card()
        elif button_id == "cash_btn" and self.status == GameStatus.GAMING:
            winning_value = self.controller.get_winning_value()
            if winning_value is not None:
                self.handle_winning(winning_value)
