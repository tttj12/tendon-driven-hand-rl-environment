# Tendon Driven Hand RL Environment

<p align="center">
  <img src="assets/cover-generated.png" alt="Tendon Driven Hand RL Environment cover" width="100%" />
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11+-1f6feb?style=flat-square">
  <img alt="Status" src="https://img.shields.io/badge/Status-Research%20Prototype-cf5c36?style=flat-square">
  <img alt="Focus" src="https://img.shields.io/badge/Focus-Tendon--Driven%20Dexterous%20Manipulation-0e9f6e?style=flat-square">
  <img alt="License" src="https://img.shields.io/badge/License-MIT-101828?style=flat-square">
</p>

An environment scaffold for reinforcement learning research on tendon-driven dexterous hands. The project is designed around tendon couplings, antagonistic actuation, pose regulation, and future multimodal experiment tooling.

## Why this repository exists

This repository is being prepared as a clean public project for research and platform integration. The immediate goal is to provide a credible, structured, and visually polished base for:

- tendon-driven hand simulation experiments
- reinforcement learning benchmarks for coupled tendon actuation
- future multimodal tooling built on top of the Xiaomi `momo` API

## 中文简介

这是一个面向“绳驱灵巧手强化学习仿真环境”的公开仓库骨架，重点展示以下能力：

- 以绳驱耦合、拮抗控制、预张力和多关节联动为核心的环境建模思路
- 面向 RL 训练和算法对比的标准化接口
- 面向后续 `momo` API 接入的实验管理、报告生成和多模态分析规划

当前代码是研究原型，但仓库结构、文档组织和扩展方向按正式项目标准整理。

## Highlights

- Tendon-space action interface instead of naive independent-joint control
- Explicit coupling matrix between tendons and joints
- Reward terms for pose tracking, effort regularization, and slack avoidance
- Minimal Gym-style API scaffold for future training backends
- Clean documentation for architecture, roadmap, and `momo` API application context

## Repository layout

```text
.
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|-- assets/
|   |-- cover-generated.png
|   `-- cover.svg
|-- docs/
|   |-- architecture.md
|   |-- momo-api-proposal.md
|   `-- roadmap.md
|-- examples/
|   `-- random_policy_rollout.py
|-- src/
|   `-- tendon_rl_env/
|       |-- __init__.py
|       `-- envs/
|           |-- __init__.py
|           `-- hand_env.py
|-- tests/
|   `-- test_env.py
|-- .gitignore
|-- LICENSE
|-- CONTRIBUTING.md
|-- pyproject.toml
`-- README.md
```

## Environment design

The current prototype models a tendon-driven finger-hand abstraction with:

- `4` controllable joints
- `6` tendon channels
- tendon coupling across proximal and distal joints
- simple passive damping and stiffness
- target pose tracking as the base task

This is intentionally compact. The goal is to keep the public scaffold readable while preserving the right abstractions for later extension into:

- multi-finger hands
- tactile events
- tension estimation
- hybrid classical control plus neural policy layers
- spiking or multimodal supervisory modules

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
python examples/random_policy_rollout.py
pytest
```

## Example

```python
from tendon_rl_env import TendonDrivenHandEnv

env = TendonDrivenHandEnv()
obs, info = env.reset(seed=7)

for _ in range(10):
    action = env.sample_action()
    obs, reward, terminated, truncated, info = env.step(action)
    if terminated or truncated:
        break
```

## Planned `momo` API usage

The repository is also structured as a strong application case for Xiaomi `momo` API access. The planned API integration focuses on research productivity rather than generic chat:

- experiment brief generation from natural-language task goals
- simulation log summarization and anomaly detection
- benchmark report drafting from rollout metrics
- multimodal inspection of rendered trajectories, plots, and videos
- bilingual technical documentation generation for research collaboration

See [docs/momo-api-proposal.md](docs/momo-api-proposal.md) for the concrete quota application framing.

## Roadmap

1. Expand the environment from pose control to grasping tasks.
2. Add tension sensors, contact events, and richer reward shaping.
3. Integrate baseline RL trainers.
4. Add multimodal experiment assistant workflows with `momo` API.
5. Benchmark sim-to-real oriented control abstractions.

Details: [docs/roadmap.md](docs/roadmap.md)

## Contributing

Contributions are welcome, especially around:

- tendon routing models
- reward design for coupled actuation
- training baselines
- evaluation tooling
- documentation and visualization

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
