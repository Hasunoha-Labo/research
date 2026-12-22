"""Check an aggregate decision and exercise the single-battle estimator."""
import json
from pathlib import Path
from math import isclose


def _passes_wins(faults_a, faults_b, r, p, min_pairs, min_parents, bounds, delta):
    lower, _upper = bounds
    return faults_a == 0 and faults_b == 0 and r >= min_pairs and p >= min_parents and lower > delta


def advantages(steps, last=0.0, gamma=0.9, lam=0.8):
    """Scalar version of time_step_advantages. Each step holds reward, value, end, advance."""
    ahead, carried = last, 0.0
    out = []
    for reward, value, end, advance in reversed(steps):
        discount = gamma if advance else 1.0
        decay = gamma * lam if advance else 1.0
        if end:
            ahead, carried = 0.0, 0.0
        carried = reward + discount * ahead - value + decay * carried
        out.append(carried)
        ahead = value
    return out[::-1]


def check():
    # A menu selection consumes no game time. A terminal step cuts off the next fight.
    paused = (0, 0, False, False)
    moving = (0, 0, False, True)
    win = (1, 0, True, True)
    for steps, expected in [
        ([paused, win], 1.0),
        ([moving, win], 0.72),
        ([moving, paused, win], 0.72),
        ([win, win], 1.0),
        ([(0, 0.25, False, True)], 0.2),
    ]:
        if not isclose(advantages(steps, last=0.5)[0], expected):
            raise ValueError(f"Unexpected estimate for {steps}")

    data = json.loads(Path(__file__).with_name("results.json").read_text(encoding="utf-8"))
    runs, starts = data["training_runs"], data["starting_conditions"]
    trials = runs * starts * data["branches_per_start"]
    before, after = data["wins_before"], data["wins_after"]
    if not (trials == 400 and 0 <= before < after <= trials):
        raise ValueError("Inconsistent counts")
    # The lower bound is supplied by the original experiment. Only that bound is used.
    if data["faults"] != 0 or not _passes_wins(
        0, 0, runs, starts, 5, 10, (data["lower_bound_points"], None), data["threshold_points"]
    ):
        raise ValueError("Reported result does not meet the decision rule")
    print(f"Before: {before}/{trials} ({before/trials:.2%})")
    print(f"After:  {after}/{trials} ({after/trials:.2%})")
    print(f"Change: {100 * (after-before)/trials:+.2f} percentage points")


if __name__ == "__main__":
    check()
