def elo_win_probability(team_a_elo: float, team_b_elo: float) -> float:
    return 1 / (1 + 10 ** ((team_b_elo - team_a_elo) / 400))
