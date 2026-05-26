# Roadmap

## Phase 1: Public prototype

- publish a clean tendon-driven environment scaffold
- document coupling assumptions and reward design
- provide simple smoke tests and examples

## Phase 2: Better simulation fidelity

- add configurable tendon routing maps
- add per-joint limits and morphology presets
- add sensor noise and tension estimation hooks

## Phase 3: RL baselines

- integrate baseline training loops
- compare joint-space and tendon-space policy interfaces
- benchmark reward ablations and slack penalties

## Phase 4: Manipulation tasks

- move from posture control to grasp stabilization
- add object contact events
- expose success metrics for dexterous tasks

## Phase 5: Multimodal workflow

- attach experiment logging and reporting utilities
- integrate Xiaomi `momo` API for summarization and analysis
- generate project-level reports from plots, metrics, and videos

## Phase 6: Sim-to-real readiness

- add actuator limits closer to hardware constraints
- track delay sensitivity and tendon hysteresis
- test controller abstractions that can transfer to a real hand
