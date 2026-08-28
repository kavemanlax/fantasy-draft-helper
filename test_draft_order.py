import pytest

from draft_order import snake_draft_order, pick_number_to_team


def test_single_round_is_straight_order():
    assert snake_draft_order(4, 1) == [1, 2, 3, 4]


def test_second_round_reverses():
    assert snake_draft_order(4, 2) == [1, 2, 3, 4, 4, 3, 2, 1]


def test_three_rounds_snakes_back_and_forth():
    assert snake_draft_order(3, 3) == [1, 2, 3, 3, 2, 1, 1, 2, 3]


def test_pick_number_to_team_first_round():
    assert pick_number_to_team(1, 4) == 1
    assert pick_number_to_team(4, 4) == 4


def test_pick_number_to_team_second_round_reverses():
    assert pick_number_to_team(5, 4) == 4
    assert pick_number_to_team(8, 4) == 1


def test_snake_draft_order_rejects_zero_teams():
    with pytest.raises(ValueError):
        snake_draft_order(0, 1)


def test_snake_draft_order_rejects_zero_rounds():
    with pytest.raises(ValueError):
        snake_draft_order(4, 0)


def test_pick_number_to_team_rejects_zero_pick_number():
    with pytest.raises(ValueError):
        pick_number_to_team(0, 4)
