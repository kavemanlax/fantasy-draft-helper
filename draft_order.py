"""Snake draft order generator for fantasy sports leagues."""


def snake_draft_order(num_teams, num_rounds):
    """Return the pick order for a snake draft.

    In a snake draft, team order reverses each round (1,2,3...3,2,1...).

    Args:
        num_teams: Number of teams in the league.
        num_rounds: Number of draft rounds.

    Returns:
        A list of team numbers (1-indexed) in the order they pick.
    """
    if num_teams < 1:
        raise ValueError("num_teams must be at least 1")
    if num_rounds < 1:
        raise ValueError("num_rounds must be at least 1")

    order = []
    for round_num in range(num_rounds):
        teams = list(range(1, num_teams + 1))
        if round_num % 2 == 1:
            teams.reverse()
        order.extend(teams)
    return order


def pick_number_to_team(pick_number, num_teams):
    """Given an overall pick number (1-indexed), return which team picks."""
    if pick_number < 1:
        raise ValueError("pick_number must be at least 1")

    zero_indexed = pick_number - 1
    round_num = zero_indexed // num_teams
    position_in_round = zero_indexed % num_teams

    if round_num % 2 == 1:
        return num_teams - position_in_round
    return position_in_round + 1
