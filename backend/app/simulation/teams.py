TEAMS = [
    {"name": "Brazil", "group": "C", "elo": 2080},
    {"name": "France", "group": "I", "elo": 2070},
    {"name": "Argentina", "group": "J", "elo": 2060},
    {"name": "England", "group": "L", "elo": 2025},
    {"name": "Spain", "group": "H", "elo": 2015},
    {"name": "Germany", "group": "E", "elo": 1980},
    {"name": "Portugal", "group": "K", "elo": 1975},
    {"name": "Netherlands", "group": "F", "elo": 1960},
    {"name": "Belgium", "group": "G", "elo": 1920},
    {"name": "Uruguay", "group": "H", "elo": 1910},
    {"name": "Colombia", "group": "K", "elo": 1890},
    {"name": "Mexico", "group": "A", "elo": 1860},
    {"name": "United States", "group": "D", "elo": 1840},
    {"name": "Morocco", "group": "C", "elo": 1830},
    {"name": "Switzerland", "group": "B", "elo": 1810},
    {"name": "Japan", "group": "F", "elo": 1800},
]


def team_elo_lookup() -> dict[str, int]:
    return {team["name"]: team["elo"] for team in TEAMS}
