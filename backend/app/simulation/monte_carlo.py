import random
from collections import defaultdict
from functools import lru_cache

import pandas as pd

from app.models import SimulationResult
from app.simulation.elo import elo_win_probability
from app.simulation.teams import TEAMS


def _play_match(
    team_a: dict[str, str | int],
    team_b: dict[str, str | int],
    rng: random.Random,
) -> dict[str, str | int]:
    probability_a = elo_win_probability(float(team_a["elo"]), float(team_b["elo"]))
    return team_a if rng.random() < probability_a else team_b


def _simulate_group(
    teams: list[dict[str, str | int]],
    rng: random.Random,
) -> list[dict[str, str | int]]:
    points = {str(team["name"]): 0 for team in teams}
    goal_difference = {str(team["name"]): 0.0 for team in teams}

    for index, team_a in enumerate(teams):
        for team_b in teams[index + 1 :]:
            probability_a = elo_win_probability(float(team_a["elo"]), float(team_b["elo"]))
            draw_probability = 0.24
            draw_start = (1 - draw_probability) * probability_a
            draw_end = draw_start + draw_probability
            roll = rng.random()

            team_a_name = str(team_a["name"])
            team_b_name = str(team_b["name"])
            expected_margin = (float(team_a["elo"]) - float(team_b["elo"])) / 400

            if roll < draw_start:
                points[team_a_name] += 3
                goal_difference[team_a_name] += 1 + max(expected_margin, 0)
                goal_difference[team_b_name] -= 1 + max(expected_margin, 0)
            elif roll < draw_end:
                points[team_a_name] += 1
                points[team_b_name] += 1
            else:
                points[team_b_name] += 3
                goal_difference[team_b_name] += 1 + max(-expected_margin, 0)
                goal_difference[team_a_name] -= 1 + max(-expected_margin, 0)

    return sorted(
        teams,
        key=lambda team: (
            points[str(team["name"])],
            goal_difference[str(team["name"])],
            int(team["elo"]),
            rng.random(),
        ),
        reverse=True,
    )


def _build_knockout_field(
    ranked_groups: dict[str, list[dict[str, str | int]]],
) -> list[dict[str, str | int]]:
    automatic_qualifiers = []
    third_place = []

    for group in sorted(ranked_groups):
        ranked = ranked_groups[group]
        automatic_qualifiers.extend(ranked[:2])
        third_place.append(ranked[2])

    best_thirds = sorted(third_place, key=lambda team: int(team["elo"]), reverse=True)[:8]
    qualifiers = automatic_qualifiers + best_thirds
    return sorted(qualifiers, key=lambda team: int(team["elo"]), reverse=True)


def _play_knockout_round(
    teams: list[dict[str, str | int]],
    rng: random.Random,
) -> list[dict[str, str | int]]:
    winners = []
    for index in range(0, len(teams), 2):
        winners.append(_play_match(teams[index], teams[index + 1], rng))
    return winners


@lru_cache(maxsize=32)
def run_tournament_simulation(
    simulations: int = 20_000,
    seed: int = 42,
) -> tuple[SimulationResult, ...]:
    rng = random.Random(seed)
    counts = {
        str(team["name"]): {
            "group": simulations,
            "round_of_32": 0,
            "round_of_16": 0,
            "quarterfinal": 0,
            "semifinal": 0,
            "final": 0,
            "win": 0,
        }
        for team in TEAMS
    }
    teams_by_group: dict[str, list[dict[str, str | int]]] = defaultdict(list)
    for team in TEAMS:
        teams_by_group[str(team["group"])].append(team)

    for _ in range(simulations):
        ranked_groups = {
            group: _simulate_group(group_teams, rng)
            for group, group_teams in teams_by_group.items()
        }

        round_of_32 = _build_knockout_field(ranked_groups)
        for team in round_of_32:
            counts[str(team["name"])]["round_of_32"] += 1

        round_of_16 = _play_knockout_round(round_of_32, rng)
        for team in round_of_16:
            counts[str(team["name"])]["round_of_16"] += 1

        quarterfinalists = _play_knockout_round(round_of_16, rng)
        for team in quarterfinalists:
            counts[str(team["name"])]["quarterfinal"] += 1

        semifinalists = _play_knockout_round(quarterfinalists, rng)
        for team in semifinalists:
            counts[str(team["name"])]["semifinal"] += 1

        finalists = _play_knockout_round(semifinalists, rng)
        for team in finalists:
            counts[str(team["name"])]["final"] += 1

        winner = _play_knockout_round(finalists, rng)[0]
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
                "round_of_32_probability": team_counts["round_of_32"] / simulations,
                "group_probability": team_counts["group"] / simulations,
            }
        )

    frame = pd.DataFrame(rows).sort_values("win_probability", ascending=False)
    return tuple(SimulationResult(**record) for record in frame.to_dict("records"))
