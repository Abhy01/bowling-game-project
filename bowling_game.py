"""
bowling_game.py

Author: Abinash Vibin
Description:
    A backend for single-player 10-pin bowling scoring.

This module implements the BowlingGame class, which can record rolls and
calculate the total score of a bowling game, applying strike and spare rules.
"""

class BowlingGame:
    """
    A class to model a single-player 10-pin bowling game.

    Methods
    -------
    roll(pins: int) -> None
        Record a roll with the given number of pins knocked down.
    score() -> int
        Calculate the total score for the game so far.
    """

    def __init__(self):
        """Initialize a new BowlingGame with an empty list of rolls."""
        self.rolls = []

    def roll(self, pins: int) -> None:
        """
        Record a roll.

        Parameters
        ----------
        pins : int
            The number of pins knocked down in this roll (0–10).

        Raises
        ------
        TypeError
            If pins is not an integer.
        ValueError
            If pins is less than 0 or greater than 10.
        """
        if not isinstance(pins, int):
            raise TypeError("pins must be an integer")
        if pins < 0 or pins > 10:
            raise ValueError("pins must be between 0 and 10")
        self.rolls.append(pins)

    def score(self) -> int:
        """
        Compute the total score for the game.

        Returns
        -------
        int
            The total score after applying spare and strike bonuses.
        """
        score = 0
        i = 0  # index into self.rolls

        for _ in range(10):  # score all 10 frames
            if self._is_strike(i):
                score += 10 + self._roll_at(i + 1) + self._roll_at(i + 2)
                i += 1
            elif self._is_spare(i):
                score += 10 + self._roll_at(i + 2)
                i += 2
            else:
                score += self._roll_at(i) + self._roll_at(i + 1)
                i += 2
        return score

    # --- helpers ---
    def _roll_at(self, idx: int) -> int:
        """
        Safe access to rolls list.

        Parameters
        ----------
        idx : int
            Index in the rolls list.

        Returns
        -------
        int
            Pins knocked down at that index, or 0 if the roll does not exist.
        """
        return self.rolls[idx] if idx < len(self.rolls) else 0

    def _is_strike(self, i: int) -> bool:
        """
        Check if a given frame is a strike.

        Parameters
        ----------
        i : int
            Index of the first roll in the frame.

        Returns
        -------
        bool
            True if strike, False otherwise.
        """
        return self._roll_at(i) == 10

    def _is_spare(self, i: int) -> bool:
        """
        Check if a given frame is a spare.

        Parameters
        ----------
        i : int
            Index of the first roll in the frame.

        Returns
        -------
        bool
            True if spare, False otherwise.
        """
        return self._roll_at(i) + self._roll_at(i + 1) == 10
