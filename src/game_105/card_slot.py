class CardSlot:
    """Single card slot behavior and scoring rules."""

    MAX_SCORE = 21
    FIVE_CARDS_LIMIT = 5
    ACE_HIGH = 11
    ACE_LOW = 1

    def __init__(self, slot_id: int) -> None:
        if isinstance(slot_id, bool) or not isinstance(slot_id, int) or slot_id not in range(5):
            raise TypeError("slot_id should be an integer between 0 and 4")
        self.id: int = slot_id
        self.shown_value: int = 0
        self.real_value: int = 0
        self.n_cards: int = 0
        self.flashing: bool = False
        self.busted: bool = False
        self.cards_no_limit: int = self.FIVE_CARDS_LIMIT

    def _add_card_on_flashing(self, card_value: int) -> None:
        if self.real_value == self.ACE_HIGH:
            added = self.ACE_LOW if card_value == self.ACE_HIGH else card_value
            self.real_value += added
            self.flashing = True
        elif card_value == 10:
            self.flashing = False
        elif card_value < 10:
            if self.real_value + card_value <= self.MAX_SCORE:
                self.real_value += card_value
            else:
                self.real_value = self.real_value - 10 + card_value
            self.flashing = False
        elif card_value == self.ACE_HIGH:
            if self.real_value + self.ACE_LOW <= self.MAX_SCORE:
                self.real_value += self.ACE_LOW
            else:
                self.real_value = self.real_value + self.ACE_LOW - 10
            self.flashing = False

    def _add_card_no_flashing(self, card_value: int) -> None:
        if card_value == self.ACE_HIGH:
            if self.real_value < self.ACE_HIGH:
                if self.n_cards >= self.cards_no_limit:
                    self.real_value += self.ACE_LOW
                else:
                    self.real_value += self.ACE_HIGH
                    self.flashing = True
            else:
                self.real_value += self.ACE_LOW
        else:
            self.real_value += card_value

    def add_card(self, card_value: int) -> bool:
        if self.flashing:
            self._add_card_on_flashing(card_value)
        else:
            self._add_card_no_flashing(card_value)

        self.shown_value = self.real_value
        self.n_cards += 1

        if self.real_value > self.MAX_SCORE:
            self.busted = True
        elif self.n_cards >= self.cards_no_limit and self.real_value <= self.MAX_SCORE:
            self.shown_value = self.MAX_SCORE

        return self.is_busted()

    def is_busted(self) -> bool:
        return self.busted
