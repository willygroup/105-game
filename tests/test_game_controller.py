import unittest
from unittest.mock import MagicMock, Mock

from game_105.card_slot import CardSlot
from game_105.game_controller import GameController
from game_105.game_model import GameModel

TEST_WINNING_VALUE_CASES: list[tuple[int, int | None]] = [
    (54, None),
    (0, None),
    (105, 10),
    (99, None),
    (104, 8),
    (100, 1),
    (103, 1),
]


class TestGameController(unittest.TestCase):
    @staticmethod
    def create_game_controller() -> GameController:
        model = Mock(spec=GameModel)

        card_slot_3 = CardSlot(3)
        card_slot_3.shown_value = 15
        card_slot_3.n_cards = 3
        card_slot_3.real_value = 15
        card_slot_3.flashing = True

        model.get_slots.return_value = (
            CardSlot(0),
            CardSlot(1),
            CardSlot(2),
            card_slot_3,
            CardSlot(4),
        )

        return GameController(model)

    def test_get_winning_value(self) -> None:
        for total_value, expected_winning in TEST_WINNING_VALUE_CASES:
            with self.subTest(total_value=total_value):
                model = GameModel()
                model.get_total = MagicMock(return_value=total_value)
                controller = GameController(model)
                self.assertEqual(controller.get_winning_value(), expected_winning)

    def test_get_slot_values(self) -> None:
        controller = self.create_game_controller()
        slot = controller.get_slot_values(3)
        self.assertEqual(slot, (15, 15, 3, True, False))


if __name__ == "__main__":
    unittest.main()
