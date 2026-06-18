from app.simulation.elo import elo_win_probability


def test_equal_elo_is_even() -> None:
    assert elo_win_probability(1800, 1800) == 0.5


def test_higher_elo_is_favored() -> None:
    assert elo_win_probability(1900, 1800) > 0.5


def test_lower_elo_is_underdog() -> None:
    assert elo_win_probability(1700, 1800) < 0.5
