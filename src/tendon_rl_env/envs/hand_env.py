from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np


@dataclass(slots=True)
class HandSpec:
    dt: float = 0.02
    episode_horizon: int = 200
    joint_limit: float = 1.2
    tension_floor: float = 0.05
    action_scale: float = 0.35
    damping: float = 0.18
    passive_stiffness: float = 0.08


class TendonDrivenHandEnv:
    """A compact tendon-driven hand environment with coupled tendon actuation.

    The model is intentionally simple: tendons act in a coupled manner across
    four joints, and the reward encourages target pose tracking while
    discouraging excessive actuation and slack events.
    """

    observation_size = 18
    action_size = 6

    def __init__(self, spec: HandSpec | None = None) -> None:
        self.spec = spec or HandSpec()
        self._rng = np.random.default_rng()
        self._step_count = 0

        # Rows are joints, columns are tendon channels.
        self._moment_arms = np.array(
            [
                [0.95, 0.25, -0.55, 0.10, 0.00, -0.15],
                [0.35, 0.85, -0.25, 0.10, 0.05, -0.10],
                [0.10, 0.55, -0.15, 0.95, 0.20, -0.25],
                [0.05, 0.30, -0.10, 0.30, 0.95, -0.70],
            ],
            dtype=np.float64,
        )

        # A small baseline pretension keeps the system away from full slack.
        self._pretension = np.array([0.28, 0.30, 0.18, 0.26, 0.24, 0.20], dtype=np.float64)
        self._target_pose = np.array([0.50, 0.35, 0.65, 0.45], dtype=np.float64)
        self._joint_pos = np.zeros(4, dtype=np.float64)
        self._joint_vel = np.zeros(4, dtype=np.float64)
        self._tension = self._pretension.copy()

    def reset(self, seed: int | None = None, target_pose: np.ndarray | None = None) -> tuple[np.ndarray, dict[str, Any]]:
        if seed is not None:
            self._rng = np.random.default_rng(seed)

        self._step_count = 0
        self._joint_pos = self._rng.uniform(low=-0.08, high=0.08, size=4)
        self._joint_vel = self._rng.uniform(low=-0.02, high=0.02, size=4)
        self._tension = self._pretension + self._rng.uniform(low=-0.02, high=0.02, size=6)
        self._target_pose = np.array(target_pose, dtype=np.float64) if target_pose is not None else np.array(
            [0.50, 0.35, 0.65, 0.45], dtype=np.float64
        )

        return self._observation(), self._info()

    def step(self, action: np.ndarray) -> tuple[np.ndarray, float, bool, bool, dict[str, Any]]:
        action = np.asarray(action, dtype=np.float64)
        if action.shape != (self.action_size,):
            raise ValueError(f"Expected action shape {(self.action_size,)}, got {action.shape}")

        self._step_count += 1
        clipped_action = np.clip(action, -1.0, 1.0)

        desired_tension = np.clip(
            self._pretension + self.spec.action_scale * clipped_action,
            0.0,
            1.0,
        )
        self._tension = 0.82 * self._tension + 0.18 * desired_tension

        joint_torque = self._moment_arms @ self._tension
        passive_torque = self.spec.passive_stiffness * self._joint_pos
        damping_torque = self.spec.damping * self._joint_vel
        net_torque = joint_torque - passive_torque - damping_torque

        self._joint_vel = self._joint_vel + self.spec.dt * net_torque
        self._joint_pos = self._joint_pos + self.spec.dt * self._joint_vel
        self._joint_pos = np.clip(self._joint_pos, -self.spec.joint_limit, self.spec.joint_limit)

        pose_error = self._joint_pos - self._target_pose
        effort = float(np.mean(np.square(clipped_action)))
        slack_penalty = float(np.mean(np.maximum(0.0, self.spec.tension_floor - self._tension)))

        reward = (
            -float(np.linalg.norm(pose_error))
            - 0.04 * effort
            - 0.30 * slack_penalty
        )

        terminated = bool(np.linalg.norm(pose_error) < 0.08)
        truncated = self._step_count >= self.spec.episode_horizon
        return self._observation(), reward, terminated, truncated, self._info()

    def sample_action(self) -> np.ndarray:
        return self._rng.uniform(low=-1.0, high=1.0, size=self.action_size)

    def render(self) -> str:
        return (
            f"step={self._step_count} "
            f"q={np.round(self._joint_pos, 3).tolist()} "
            f"tension={np.round(self._tension, 3).tolist()} "
            f"target={np.round(self._target_pose, 3).tolist()}"
        )

    def _observation(self) -> np.ndarray:
        return np.concatenate(
            [
                self._joint_pos,
                self._joint_vel,
                self._tension,
                self._target_pose,
            ]
        ).astype(np.float32)

    def _info(self) -> dict[str, Any]:
        pose_error = self._joint_pos - self._target_pose
        return {
            "step_count": self._step_count,
            "pose_error_norm": float(np.linalg.norm(pose_error)),
            "mean_tension": float(np.mean(self._tension)),
            "slack_channels": int(np.sum(self._tension < self.spec.tension_floor)),
        }
