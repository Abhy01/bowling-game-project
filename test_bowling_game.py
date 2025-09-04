"""
test_bowling_game.py

Author: Abinash Vibin
Description:
    Unit tests for the BowlingGame class.

This module uses pytest-style test functions to verify correctness of
the BowlingGame implementation. It covers scenarios such as:
    - Gutter game
    - All ones
    - Spares
    - Strikes
    - Perfect game
    - Regular open-frame games
"""

from bowling_game import BowlingGame


def roll_many(game, pins_list):
    """
    Helper function to roll a sequence of pins.

    Parameters
    ----------
    game : BowlingGame
        The BowlingGame instance under test.
    pins_list : list[int]
        A list of integers representing the number of pins knocked down
        in each roll.
    """
    for p in pins_list:
        game.roll(p)


def test_gutter_game():
    """
    Test a gutter game (20 rolls of 0).
    Expected score: 0
    """
    g = BowlingGame()
    roll_many(g, [0] * 20)
    assert g.score() == 0


def test_all_ones():
    """
    Test a game of all ones (20 rolls of 1).
    Expected score: 20
    """
    g = BowlingGame()
    roll_many(g, [1] * 20)
    assert g.score() == 20


def test_one_spare_then_three():
    """
    Test a spare followed by a 3.
    Rolls: 5, 5, 3, then 17 zeros
    Expected score: 16
    """
    g = BowlingGame()
    roll_many(g, [5, 5, 3] + [0] * 17)  # 10 + 3 + 3 = 16
    assert g.score() == 16


def test_one_strike_then_three_four():
    """
    Test a strike followed by 3 and 4.
    Rolls: 10, 3, 4, then 16 zeros
    Expected score: 24
    """
    g = BowlingGame()
    roll_many(g, [10, 3, 4] + [0] * 16)  # 10 + 3 + 4 + 3 + 4 = 24
    assert g.score() == 24


def test_perfect_game():
    """
    Test a perfect game (12 strikes).
    Expected score: 300
    """
    g = BowlingGame()
    roll_many(g, [10] * 12)
    assert g.score() == 300


def test_all_spares_fives():
    """
    Test all spares with 5 pins each roll (21 rolls of 5).
    Expected score: 150
    """
    g = BowlingGame()
    roll_many(g, [5] * 21)
    assert g.score() == 150


def test_regular_game_from_examples():
    """
    Test a regular game with mixed rolls (no strikes or spares).
    Rolls: [3,4, 2,5, 1,6, 4,2, 8,1, 7,1, 5,3, 2,3, 4,3, 2,6]
    Expected score: 72
    """
    g = BowlingGame()
    roll_many(g, [3, 4, 2, 5, 1, 6, 4, 2, 8, 1, 7, 1, 5, 3, 2, 3, 4, 3, 2, 6])
    assert g.score() == 72
