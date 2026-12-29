# Learning-Algorithms

Implementations of several classic **learning dynamics** from game theory — algorithms by which a player iteratively updates their strategy in a repeated game based on their opponent's observed play. Built against a UC Berkeley-style autograder framework.

## Overview

All solution code lives in `algorithms.py`. Each player's payoffs are given as a matrix (`game`), and each dynamic is implemented as a function or class whose `updateStrategy` method takes the opponent's most recent (mixed) strategy and returns the player's own next strategy as a probability vector over their actions.

### Implemented dynamics

- **`expectedValues(game, opponentStrategy)`** — computes a player's expected payoff for each of their actions, given the opponent's current mixed strategy. Used as a building block by every dynamic below.
- **`bestResponseDynamics(game, opponentStrategy)`** — plays a pure best response (puts all probability on the action with highest expected value) to the opponent's current strategy.
- **`FictitiousPlay`** — tracks the empirical frequency of the opponent's past actions as a belief about their strategy, and best-responds to that belief each round.
- **`SmoothedFictitiousPlay`** — like fictitious play, but instead of a pure best response, plays a softmax ("logit") distribution over actions scaled by a temperature parameter `gamma`, so the resulting strategy stays mixed rather than jumping between pure strategies.
- **`RegretMatching`** — tracks cumulative counterfactual regret for each action (how much better that action would have done versus the strategy actually played) and chooses actions with probability proportional to positive regret.
- **`OptimisticRegretMatching`** — a regret-matching variant that uses a predictive/optimistic regret update (weighting the most recent regret more heavily, `2 × regret − lastRegret`), which converges faster in certain games.

### Constructed counterexamples

Several problems ask for specific games and/or initial beliefs (priors) that produce a particular convergence behavior — these are hand-picked constants rather than algorithms:

- `MPPrior1` / `MPPrior2` — priors for Matching Pennies where fictitious play's *current strategy* never settles, but the *empirical distribution* of play still converges.
- `ShapleyPrior1` / `ShapleyPrior2` — priors for the Shapley game (a classic rock-paper-scissors-like cyclic game) where fictitious play's empirical distribution fails to converge at all.
- `P8Game1/2`, `P8Prior1/2` — a game/prior pair where best-response self-play does not converge to a pure Nash equilibrium, but fictitious play does reach it as a steady state.
- `P9Game1/2`, `P9Prior1/2` — the reverse: best-response self-play converges to a pure Nash equilibrium, but fictitious play does not.
- `P10Game1/2`, `P10Prior1/2` — a 2×2 game where smoothed fictitious play's current strategy converges to a mixed Nash equilibrium, but regret matching's current strategy does not (even though both converge in their empirical distributions).

## Files

- `algorithms.py` — all solution code described above
- `autograder.py` — the (UC Berkeley AI course) autograder harness that defines the test games (Prisoner's Dilemma, Matching Pennies, Shapley Game, etc.) and checks each implementation/counterexample against expected behavior
- `Project2.pdf` — the original assignment handout with background, math, and problem statements

## Running the tests

```bash
python autograder.py
```

Grade a single question:
```bash
python autograder.py -q q3
```

## Context

This was built as coursework in CS 407 on learning in games — implementing and contrasting several standard no-regret / best-response-style learning dynamics, and constructing games and priors that separate their convergence properties (current strategy vs. empirical distribution, self-play vs. against a fixed opponent).

## Attribution

`autograder.py` is adapted from the UC Berkeley Pacman AI projects' autograder (`ai.berkeley.edu`), reused here as the test harness for this game-theory assignment.
