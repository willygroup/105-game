import random

from game_105.card_slot import CardSlot

Card = tuple[str, int]


class GameModel:
    """Core game state and deck logic."""

    CARDS: tuple[Card, ...] = (
        ("A", 11),
        ("2", 2),
        ("3", 3),
        ("4", 4),
        ("5", 5),
        ("6", 6),
        ("7", 7),
        ("8", 8),
        ("9", 9),
        ("10", 10),
        ("J", 10),
        ("Q", 10),
        ("K", 10),
    )

    def __init__(self) -> None:
        self._slots: tuple[CardSlot, ...] = ()
        self.restart()

    def restart(self) -> None:
        self._slots = tuple(CardSlot(idx) for idx in range(5))

    def add_card_to_slot(self, slot_id: int, card_value: int) -> bool:
        return self._slots[slot_id].add_card(card_value)

    def get_slots(self) -> tuple[CardSlot, ...]:
        return self._slots

    def get_total(self) -> int:
        return sum(slot.shown_value for slot in self._slots)

    def a_slot_is_flashing(self) -> bool:
        return any(slot.flashing for slot in self._slots)

    def is_busted(self) -> bool:
        return any(slot.is_busted() for slot in self._slots)

    def draw_a_card(self) -> Card:
        return random.choice(self.CARDS)

    def check_will_be_busted(self, card_value: int) -> bool:
        effective_value = 1 if card_value == 11 else card_value
        if self.a_slot_is_flashing():
            return False
        return all(slot.real_value + effective_value > CardSlot.MAX_SCORE for slot in self._slots)

    def withdraw_condition(self) -> bool:
        return 100 <= self.get_total() <= 105
