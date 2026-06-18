def calculate_edge(model_probability: float, market_price: float) -> float:
    return model_probability - market_price


def confidence_label(edge: float, spread: float, liquidity: float) -> str:
    abs_edge = abs(edge)

    if abs_edge >= 0.08 and spread <= 0.03 and liquidity >= 25_000:
        return "Strong"
    if abs_edge >= 0.04 and spread <= 0.05:
        return "Medium"
    return "Weak"


def edge_label(edge: float) -> str:
    if edge > 0:
        return "Model higher"
    if edge < 0:
        return "Market higher"
    return "Even"
