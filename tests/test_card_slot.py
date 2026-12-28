import unittest

from game_105.card_slot import CardSlot

BAD_ARGS_LIST: list[tuple[object, type[Exception]]] = [
    (None, TypeError),
    ("", TypeError),
    ("3", TypeError),
    (True, TypeError),
    (-1, TypeError),
    (6, TypeError),
]

GOOD_ARGS_LIST: list[tuple[int, int]] = [
    (0, 0),
    (1, 1),
    (2, 2),
    (3, 3),
    (4, 4),
]

# ((shown_value, real_value, n_cards, flashing, busted), card_value, expected_values)
ADD_CARD_LIST: list[
    tuple[tuple[int, int, int, bool, bool], int, tuple[int, int, int, bool, bool]]
] = [
    ((3, 3, 1, False, False), 5, (8, 8, 2, False, False)),
    ((3, 3, 1, False, False), 11, (14, 14, 2, True, False)),
    ((20, 20, 4, False, False), 3, (23, 23, 5, False, True)),
    ((21, 16, 5, False, False), 3, (21, 19, 6, False, False)),
    ((21, 16, 5, True, False), 7, (21, 13, 6, False, False)),
    ((21, 21, 3, False, False), 7, (28, 28, 4, False, True)),
    ((10, 10, 1, False, False), 11, (21, 21, 2, True, False)),
    ((0, 0, 0, False, False), 11, (11, 11, 1, True, False)),
    ((13, 13, 2, True, False), 11, (14, 14, 3, False, False)),
    ((20, 20, 3, False, False), 11, (21, 21, 4, False, False)),
    ((11, 11, 3, False, False), 11, (12, 12, 4, False, False)),
    ((11, 11, 1, True, False), 11, (12, 12, 2, True, False)),
]


class TestCardSlot(unittest.TestCase):
    @staticmethod
    def create_busted_card_slot() -> CardSlot:
        card_slot = CardSlot(0)
        card_slot.shown_value = 22
        card_slot.real_value = 22
        card_slot.n_cards = 4
        card_slot.flashing = False
        card_slot.busted = True
        return card_slot

    def test_init_with_bad_args(self) -> None:
        for invalid_id, expected_exc in BAD_ARGS_LIST:
            with self.subTest(invalid_id=invalid_id), self.assertRaises(expected_exc):
                CardSlot(invalid_id)  # type: ignore[arg-type]

    def test_init_with_valid_args(self) -> None:
        for slot_id, expected_id in GOOD_ARGS_LIST:
            with self.subTest(slot_id=slot_id):
                slot = CardSlot(slot_id)
                self.assertEqual(slot.id, expected_id)

    def test_add_card(self) -> None:
        for initial, card_value, expected in ADD_CARD_LIST:
            with self.subTest(initial=initial, card_value=card_value):
                slot = CardSlot(0)
                (
                    slot.shown_value,
                    slot.real_value,
                    slot.n_cards,
                    slot.flashing,
                    slot.busted,
                ) = initial

                result = slot.add_card(card_value)

                self.assertEqual(slot.shown_value, expected[0])
                self.assertEqual(slot.real_value, expected[1])
                self.assertEqual(slot.n_cards, expected[2])
                self.assertEqual(slot.flashing, expected[3])
                self.assertEqual(slot.busted, expected[4])
                self.assertEqual(result, expected[4])

    def test_is_busted(self) -> None:
        card_slot = self.create_busted_card_slot()
        self.assertTrue(card_slot.is_busted())


if __name__ == "__main__":
    unittest.main()
