import pytest

from app.services.edge_service import calculate_edge, confidence_label, edge_label


def test_positive_edge() -> None:
    edge = calculate_edge(0.18, 0.14)
    assert edge == pytest.approx(0.04)
    assert edge_label(edge) == "Model higher"


def test_negative_edge() -> None:
    edge = calculate_edge(0.08, 0.12)
    assert round(edge, 2) == -0.04
    assert edge_label(edge) == "Market higher"


def test_confidence_labels() -> None:
    assert confidence_label(0.09, 0.02, 30_000) == "Strong"
    assert confidence_label(0.05, 0.04, 10_000) == "Medium"
    assert confidence_label(0.02, 0.02, 50_000) == "Weak"
