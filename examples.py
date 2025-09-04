"""
examples.py


Description:
    This module demonstrates various bowling game scenarios
    using the BowlingGame class. It includes examples such as:
    - A mixed example game
    - A perfect game
    - A game of all spares
    - A gutter game
    - A regular open-frame game

These functions can be used for demonstration, testing, and validation
of the scoring logic in bowling_game.py.
"""

from bowling_game import BowlingGame


def print_game_results(game_name, rolls, expected_score, actual_score):
    """
    Print the results of a bowling game in a formatted way.

    Parameters
    ----------
    game_name : str
        The name of the game scenario.
    rolls : list[int]
        A list of rolls (pins knocked down per roll).
    expected_score : int
        The expected score based on bowling rules.
    actual_score : int
        The calculated score from the BowlingGame class.
    """
    print(f"\n{game_name}:")
    print(f"Rolls: {rolls}")
    print(f"Expected score: {expected_score}")
    print(f"Actual score:   {actual_score}")
    print(f"Correct implementation: {'YES' if actual_score == expected_score else 'NO'}")


def example_game():
    """
    Demonstrate an example game with strikes, spares, and open frames.

    Returns
    -------
    int
        The actual score computed by BowlingGame.
    """
    game = BowlingGame()
    rolls = []

    game.roll(10); rolls.append(10)           # Frame 1: Strike
    game.roll(3); game.roll(6); rolls.extend([3, 6])   # Frame 2
    game.roll(5); game.roll(5); rolls.extend([5, 5])   # Frame 3: Spare
    game.roll(8); game.roll(1); rolls.extend([8, 1])   # Frame 4
    game.roll(10); rolls.append(10)           # Frame 5: Strike
    game.roll(10); rolls.append(10)           # Frame 6: Strike
    game.roll(10); rolls.append(10)           # Frame 7: Strike
    game.roll(9); game.roll(0); rolls.extend([9, 0])   # Frame 8
    game.roll(7); game.roll(3); rolls.extend([7, 3])   # Frame 9: Spare
    game.roll(10); game.roll(10); game.roll(8); rolls.extend([10, 10, 8]) # Frame 10

    actual_score = game.score()
    expected_score = 190
    print_game_results("Example Game", rolls, expected_score, actual_score)
    return actual_score


def perfect_game():
    """
    Demonstrate a perfect game (12 strikes).

    Returns
    -------
    int
        The actual score computed by BowlingGame (should be 300).
    """
    game = BowlingGame()
    rolls = []
    for _ in range(12):
        game.roll(10); rolls.append(10)
    actual_score = game.score()
    expected_score = 300
    print_game_results("Perfect Game", rolls, expected_score, actual_score)
    return actual_score


def all_spares():
    """
    Demonstrate a game of all spares (21 rolls of 5 pins each).

    Returns
    -------
    int
        The actual score computed by BowlingGame (should be 150).
    """
    game = BowlingGame()
    rolls = []
    for _ in range(21):
        game.roll(5); rolls.append(5)
    actual_score = game.score()
    expected_score = 150
    print_game_results("All Spares", rolls, expected_score, actual_score)
    return actual_score


def gutter_game():
    """
    Demonstrate a gutter game (all rolls knock down 0 pins).

    Returns
    -------
    int
        The actual score computed by BowlingGame (should be 0).
    """
    game = BowlingGame()
    rolls = []
    for _ in range(20):
        game.roll(0); rolls.append(0)
    actual_score = game.score()
    expected_score = 0
    print_game_results("Gutter Game", rolls, expected_score, actual_score)
    return actual_score


def regular_game():
    """
    Demonstrate a regular game with open frames (no strikes or spares).

    Returns
    -------
    int
        The actual score computed by BowlingGame (should be 72).
    """
    game = BowlingGame()
    rolls = [3,4, 2,5, 1,6, 4,2, 8,1, 7,1, 5,3, 2,3, 4,3, 2,6]
    for pins in rolls:
        game.roll(pins)
    actual_score = game.score()
    expected_score = 72
    print_game_results("Regular Game", rolls, expected_score, actual_score)
    return actual_score


def main():
    """
    Run all example bowling games and print their results.
    """
    print("BOWLING GAME EXAMPLES")
    print("=====================")
    example_game()
    perfect_game()
    all_spares()
    gutter_game()
    regular_game()


if __name__ == "__main__":
    main()
