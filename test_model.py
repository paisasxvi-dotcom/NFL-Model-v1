from nfl_predictions import (
    predict_game,
    calculate_edge,
    get_pick
)


def test_prediction():
    assert predict_game(90, 85) == 6.5


def test_ats_edge():
    assert calculate_edge(6.5, -3.0) == 3.5


def test_qualifying_pick():
    assert get_pick(5.0) == "HOME"
    assert get_pick(-5.0) == "AWAY"
    assert get_pick(2.0) == "NO BET"


if __name__ == "__main__":
    test_prediction()
    test_ats_edge()
    test_qualifying_pick()
    print("All NFL model tests passed!")
