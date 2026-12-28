import unittest

from game_105.game_model import GameModel

TEST_WILL_BE_BUSTED: list[tuple[tuple[int, int, int, int, int], int, bool]] = [
    ((10, 11, 21, 20, 5), 10, False),
    ((0, 0, 0, 0, 0), 11, False),
    ((12, 12, 12, 12, 12), 10, True),
    ((21, 21, 21, 21, 20), 11, False),
    ((21, 21, 21, 21, 20), 5, True),
]

TEST_WITHDRAW_TOTAL_CASES: list[tuple[tuple[int, int, int, int, int], int, bool]] = [
    ((10, 11, 21, 30, 5), 77, False),
    ((0, 0, 0, 0, 0), 0, False),
    ((21, 21, 21, 21, 21), 105, True),
    ((11, 10, 10, 10, 10), 51, False),
    ((21, 21, 20, 21, 21), 104, True),
    ((21, 21, 18, 21, 21), 102, True),
]

TEST_FLASHING_SLOTS_CASES: list[tuple[tuple[bool, bool, bool, bool, bool], bool]] = [
    ((True, False, False, False, False), True),
    ((False, False, False, False, False), False),
    ((False, False, False, True, False), True),
    ((False, False, True, False, False), True),
    ((False, True, False, False, True), True),
]

TEST_BUSTED_SLOTS_CASES: list[tuple[tuple[bool, bool, bool, bool, bool], bool]] = [
    ((True, False, False, False, False), True),
    ((False, False, False, False, False), False),
    ((False, False, False, True, False), True),
    ((False, False, True, False, False), True),
    ((False, True, False, False, False), True),
]


class TestGameModel(unittest.TestCase):
    @staticmethod
    def set_real_values_in_model(model: GameModel, values: tuple[int, ...]) -> None:
        for index, value in enumerate(values):
            model.get_slots()[index].real_value = value

    @staticmethod
    def set_shown_values_in_model(model: GameModel, values: tuple[int, ...]) -> None:
        for index, value in enumerate(values):
            model.get_slots()[index].shown_value = value

    @staticmethod
    def set_flashing_in_model(model: GameModel, values: tuple[bool, ...]) -> None:
        for index, value in enumerate(values):
            model.get_slots()[index].flashing = value

    @staticmethod
    def set_busted_in_model(model: GameModel, values: tuple[bool, ...]) -> None:
        for index, value in enumerate(values):
            model.get_slots()[index].busted = value

    def test_get_total(self) -> None:
        for values, expected_total, _ in TEST_WITHDRAW_TOTAL_CASES:
            with self.subTest(values=values):
                model = GameModel()
                self.set_shown_values_in_model(model, values)
                self.assertEqual(model.get_total(), expected_total)

    def test_a_slot_is_flashing(self) -> None:
        for values, expected_flashing in TEST_FLASHING_SLOTS_CASES:
            with self.subTest(values=values):
                model = GameModel()
                self.set_flashing_in_model(model, values)
                self.assertEqual(model.a_slot_is_flashing(), expected_flashing)

    def test_is_busted(self) -> None:
        for values, expected_busted in TEST_BUSTED_SLOTS_CASES:
            with self.subTest(values=values):
                model = GameModel()
                self.set_busted_in_model(model, values)
                self.assertEqual(model.is_busted(), expected_busted)

    def test_will_be_busted(self) -> None:
        for values, card_value, expected_busted in TEST_WILL_BE_BUSTED:
            with self.subTest(values=values, card_value=card_value):
                model = GameModel()
                self.set_real_values_in_model(model, values)
                self.assertEqual(model.check_will_be_busted(card_value), expected_busted)

    def test_check_withdraw_condition(self) -> None:
        for values, _, withdraw_cond in TEST_WITHDRAW_TOTAL_CASES:
            with self.subTest(values=values):
                model = GameModel()
                self.set_shown_values_in_model(model, values)
                self.assertEqual(model.withdraw_condition(), withdraw_cond)

    def test_draw_a_card(self) -> None:
        model = GameModel()
        for _ in range(1000):
            self.assertIn(model.draw_a_card(), GameModel.CARDS)


if __name__ == "__main__":
    unittest.main()
