# Architecture

## Problem framing

This project treats a tendon-driven dexterous hand as a layered control problem rather than a plain end-to-end policy benchmark.

The current prototype assumes:

- coupled tendon routing
- antagonistic behavior between flexor-like and extensor-like channels
- non-negligible pretension requirements
- a pose tracking task as the first stable benchmark

## Control stack

The design follows a practical hybrid pattern:

1. low-level actuation logic maintains stable tendon commands and basic limits
2. tendon coupling maps translate tendon effort into joint motion
3. the environment exposes a task-level interface for RL policies
4. future supervisory modules can add multimodal analysis or adaptive strategies

This is deliberately safer and easier to extend than pretending each joint is independently actuated.

## Current state representation

The default observation vector includes:

- joint position
- joint velocity
- tendon tension
- target pose

This keeps the task interpretable and useful for baseline algorithms.

## Reward structure

The base reward combines:

- target pose tracking
- action energy regularization
- slack avoidance

These terms are enough to show the intended research direction:

- move the hand toward a useful posture
- avoid wasting effort through excessive co-contraction
- preserve physically meaningful tendon loading

## Why the tendon-space interface matters

Many tendon-driven systems cannot be modeled honestly with independent-joint actions. In practice:

- one tendon influences multiple joints
- couplings can be a design feature, not just an error term
- extensor and flexor groups interact through pretension
- slack events reduce effective control authority

The public scaffold therefore keeps tendon couplings visible in code and documentation.

## Near-term extensions

- multi-finger morphology
- tension estimation and sensor noise models
- contact events and grasp tasks
- baseline RL trainers
- hybrid classical control plus learned supervisory modules
