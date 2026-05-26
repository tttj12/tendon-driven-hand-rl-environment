# Contributing

## Scope

This repository is currently a research prototype for tendon-driven dexterous hand simulation. Contributions should improve one of the following:

- environment fidelity
- tendon or joint modeling clarity
- training interfaces
- evaluation and logging
- documentation quality

## Guidelines

- Keep the environment API simple and explicit.
- Prefer tendon-space reasoning over hiding all mechanics behind joint commands.
- Document assumptions when adding couplings, limits, or reward terms.
- Add or update tests for non-trivial behavior changes.
- Keep public-facing documentation readable for both robotics and platform reviewers.

## Recommended workflow

1. Create a focused branch.
2. Make the smallest coherent change.
3. Add a test or validation script where practical.
4. Update docs if behavior or interfaces changed.
5. Open a pull request with a short problem statement and result summary.
