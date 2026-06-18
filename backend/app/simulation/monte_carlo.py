import random
from functools import lru_cache

import pandas as pd

from app.models import SimulationResult
from app.simulation.elo import elo_win_probability
from app.simulation.teams import TEAMS


def _play_round(
    teams: list[dict[str, str | int]],
    rng: random.Random,
) -> list[dict[str, str | int]]:
    winners = []
    for index in range(0, len(teams), 2):
        team_a = teams[index]
        team_b = teams[index + 1]
        probability_a = elo_win_probability(float(team_a["elo"]), float(team_b["elo"]))
        winners.append(team_a if rng.random() < probability_a else team_b)
    return winners


@lru_cache(maxsize=32)
def run_tournament_simulation(
    simulations: int = 20_000,
    seed: int = 42,
) -> tuple[SimulationResult, ...]:
    rng = random.Random(seed)
    counts = {
        str(team["name"]): {
            "round_of_16": simulations,
            "quarterfinal": 0,
            "semifinal": 0,
            "final": 0,
            "win": 0,
        }
        for team in TEAMS
    }

    for _ in range(simulations):
        round_of_16 = list(TEAMS)
        quarterfinalists = _play_round(round_of_16, rng)
        for team in quarterfinalists:
            counts[str(team["name"])]["quarterfinal"] += 1

        semifinalists = _play_round(quarterfinalists, rng)
        for team in semifinalists:
            counts[str(team["name"])]["semifinal"] += 1

        finalists = _play_round(semifinalists, rng)
        for team in finalists:
            counts[str(team["name"])]["final"] += 1

        winner = _play_round(finalists, rng)[0]
        counts[str(winner["name"])]["win"] += 1

    rows = []
    for team_name, team_counts in counts.items():
        rows.append(
            {
                "team": team_name,
                "win_probability": team_counts["win"] / simulations,
                "final_probability": team_counts["final"] / simulations,
                "semifinal_probability": team_counts["semifinal"] / simulations,
                "quarterfinal_probability": team_counts["quarterfinal"] / simulations,
                "round_of_16_probability": team_counts["round_of_16"] / simulations,
            }
        )

    frame = pd.DataFrame(rows).sort_values("win_probability", ascending=False)
    return tuple(SimulationResult(**record) for record in frame.to_dict("records"))
