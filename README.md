# Fantasy Draft Helper

Small utilities for running a fantasy sports snake draft.

## What's here

- `draft_order.py` — generate the full pick order for a snake draft, or look
  up which team holds a given overall pick number.
- `test_draft_order.py` — unit tests (pytest).

## Usage

```python
from draft_order import snake_draft_order, pick_number_to_team

# Full order for a 4-round draft, deals with the "snake" reversal each round
order = snake_draft_order(num_teams=8, num_rounds=4)

# Which team is on the clock for overall pick #12?
team = pick_number_to_team(pick_number=12, num_teams=8)
```

## Running tests

```bash
pip install pytest
pytest
```
