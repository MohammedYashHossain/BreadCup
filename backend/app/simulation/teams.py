TEAMS = [
    {"name": "Mexico", "group": "A", "elo": 1815},
    {"name": "Korea Republic", "group": "A", "elo": 1795},
    {"name": "Czechia", "group": "A", "elo": 1810},
    {"name": "South Africa", "group": "A", "elo": 1690},
    {"name": "Canada", "group": "B", "elo": 1775},
    {"name": "Qatar", "group": "B", "elo": 1680},
    {"name": "Switzerland", "group": "B", "elo": 1810},
    {"name": "Bosnia and Herzegovina", "group": "B", "elo": 1765},
    {"name": "Brazil", "group": "C", "elo": 2080},
    {"name": "Morocco", "group": "C", "elo": 1830},
    {"name": "Haiti", "group": "C", "elo": 1540},
    {"name": "Scotland", "group": "C", "elo": 1760},
    {"name": "United States", "group": "D", "elo": 1840},
    {"name": "Paraguay", "group": "D", "elo": 1785},
    {"name": "Australia", "group": "D", "elo": 1745},
    {"name": "Türkiye", "group": "D", "elo": 1825},
    {"name": "Germany", "group": "E", "elo": 1980},
    {"name": "Cote d'Ivoire", "group": "E", "elo": 1765},
    {"name": "Ecuador", "group": "E", "elo": 1845},
    {"name": "Curacao", "group": "E", "elo": 1600},
    {"name": "Netherlands", "group": "F", "elo": 1960},
    {"name": "Japan", "group": "F", "elo": 1800},
    {"name": "Sweden", "group": "F", "elo": 1815},
    {"name": "Tunisia", "group": "F", "elo": 1715},
    {"name": "Belgium", "group": "G", "elo": 1920},
    {"name": "Egypt", "group": "G", "elo": 1740},
    {"name": "IR Iran", "group": "G", "elo": 1790},
    {"name": "New Zealand", "group": "G", "elo": 1575},
    {"name": "Spain", "group": "H", "elo": 2015},
    {"name": "Cabo Verde", "group": "H", "elo": 1665},
    {"name": "Saudi Arabia", "group": "H", "elo": 1660},
    {"name": "Uruguay", "group": "H", "elo": 1910},
    {"name": "France", "group": "I", "elo": 2070},
    {"name": "Senegal", "group": "I", "elo": 1785},
    {"name": "Iraq", "group": "I", "elo": 1690},
    {"name": "Norway", "group": "I", "elo": 1835},
    {"name": "Argentina", "group": "J", "elo": 2060},
    {"name": "Algeria", "group": "J", "elo": 1740},
    {"name": "Austria", "group": "J", "elo": 1840},
    {"name": "Jordan", "group": "J", "elo": 1625},
    {"name": "Portugal", "group": "K", "elo": 1975},
    {"name": "DR Congo", "group": "K", "elo": 1695},
    {"name": "Uzbekistan", "group": "K", "elo": 1665},
    {"name": "Colombia", "group": "K", "elo": 1890},
    {"name": "England", "group": "L", "elo": 2025},
    {"name": "Croatia", "group": "L", "elo": 1865},
    {"name": "Ghana", "group": "L", "elo": 1700},
    {"name": "Panama", "group": "L", "elo": 1620},
]


TEAM_ALIASES = {
    "Côte d'Ivoire": "Cote d'Ivoire",
    "Ivory Coast": "Cote d'Ivoire",
    "Congo DR": "DR Congo",
    "Democratic Republic of Congo": "DR Congo",
    "Cape Verde": "Cabo Verde",
    "Iran": "IR Iran",
    "South Korea": "Korea Republic",
    "Korea": "Korea Republic",
    "USA": "United States",
    "US": "United States",
    "United States of America": "United States",
    "Curacao": "Curacao",
    "Curaçao": "Curacao",
    "Turkey": "Türkiye",
    "Turkiye": "Türkiye",
}


def team_elo_lookup() -> dict[str, int]:
    return {team["name"]: team["elo"] for team in TEAMS}


def normalize_team_name(team_name: str) -> str:
    cleaned = team_name.strip()
    return TEAM_ALIASES.get(cleaned, cleaned)
