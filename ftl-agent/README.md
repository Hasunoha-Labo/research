# FTL-Agent · Reinforcement learning in FTL

English · [日本語](README.ja.md) · [All projects](../README.md)

How can an agent win a battle without spending resources it will need later? We study this problem in *FTL: Faster Than Light*. The policy selects actions using information available to the player. Our longer-term goal is to finish a run on Hard with the Kestrel A and Advanced Edition enabled.

## One battle at a time

We first tested whether training with Proximal Policy Optimization (PPO) improved the chance of winning a single battle. We sampled actions from the policy's probability distribution. Always choosing the most likely action is a different evaluation.

| Policy | Wins | Trials | Win rate |
| --- | ---: | ---: | ---: |
| Before training | 15 | 400 | 3.75% |
| After training | 252 | 400 | 63.00% |

The difference was 59.25 percentage points. We evaluated 10 training runs on the same 20 starting conditions, each with two branches. These were held apart from training. The 400 trials per policy share starting conditions. Single-battle results cannot tell us how often the agent finishes the game.

## Run the checks

From the repository root with Python 3, run

```sh
python3 ftl-agent/check.py
```

[check.py](check.py) tests how the agent credits earlier decisions for later rewards. In a synthetic example, a win one game step away contributes `0.9 × 0.8 = 0.72` to the previous advantage estimate. An extra action while paused leaves it at 0.72. A new battle starts a separate calculation.

The script also prints both win rates and the change using [results.json](results.json). It checks the original decision rule using the reported lower bound of 46 percentage points and a threshold of 5 points. It cannot recompute the interval from totals or train a new policy.

## Provenance

Experiment `c2-prod8`, evaluation revision `964cd9b`, events `d58097b7`. The summary and code come from revision `267555b9`. We extracted `_passes_wins` from `learn/check2.py` and adapted its tensor calculation of generalized advantage estimation to one sequence of scalar values. The sample parameters illustrate the arithmetic. The game, weights and individual episodes are not included.
