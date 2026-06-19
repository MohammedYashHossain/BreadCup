from app.simulation.monte_carlo import run_tournament_simulation
from app.simulation.teams import TEAMS


def test_simulation_returns_all_teams() -> None:
    results = run_tournament_simulation(500, seed=7)
    assert {result.team for result in results} == {team["name"] for team in TEAMS}
    assert len(results) == 48


def test_probabilities_are_between_zero_and_one() -> None:
    results = run_tournament_simulation(500, seed=7)
    for result in results:
        assert 0 <= result.win_probability <= 1
        assert 0 <= result.final_probability <= 1
        assert 0 <= result.semifinal_probability <= 1
        assert 0 <= result.quarterfinal_probability <= 1
        assert 0 <= result.round_of_16_probability <= 1
        assert 0 <= result.round_of_32_probability <= 1
        assert result.group_probability == 1.0


def test_win_probabilities_sum_to_one() -> None:
    results = run_tournament_simulation(2_000, seed=7)
    assert sum(result.win_probability for result in results) == 1.0
