from game_105.game_model import Card, GameModel

SlotState = tuple[int, int, int, bool, bool]


class GameController:
    """Mediator between the game model and the user interface."""

    def __init__(self, model: GameModel) -> None:
        self.model: GameModel = model

    def restart(self) -> None:
        self.model.restart()

    def draw_a_card(self) -> Card:
        return self.model.draw_a_card()

    def get_total(self) -> int:
        return self.model.get_total()

    def check_will_be_busted(self, card_value: int) -> bool:
        return self.model.check_will_be_busted(card_value)

    def get_winning_value(self) -> int | None:
        total = self.model.get_total()
        if total == 105:
            return 10
        if total == 104:
            return 8
        if 99 < total < 104:
            return 1
        return None

    def add_card_to_slot(self, slot_id: int, card_value: int) -> bool:
        return self.model.add_card_to_slot(slot_id, card_value)

    def get_slot_values(self, slot_id: int) -> SlotState:
        slot = self.model.get_slots()[slot_id]
        return (
            slot.shown_value,
            slot.real_value,
            slot.n_cards,
            slot.flashing,
            slot.is_busted(),
        )
