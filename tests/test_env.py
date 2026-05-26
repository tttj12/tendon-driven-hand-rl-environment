import numpy as np

from tendon_rl_env import TendonDrivenHandEnv


def test_reset_and_step_shapes() -> None:
    env = TendonDrivenHandEnv()
    observation, info = env.reset(seed=123)

    assert observation.shape == (18,)
    assert "pose_error_norm" in info

    next_observation, reward, terminated, truncated, step_info = env.step(np.zeros(6, dtype=np.float64))
    assert next_observation.shape == (18,)
    assert isinstance(reward, float)
    assert isinstance(terminated, bool)
    assert isinstance(truncated, bool)
    assert "mean_tension" in step_info


def test_action_shape_validation() -> None:
    env = TendonDrivenHandEnv()
    env.reset(seed=0)

    try:
        env.step(np.zeros(3, dtype=np.float64))
    except ValueError as exc:
        assert "Expected action shape" in str(exc)
    else:
        raise AssertionError("Expected ValueError for invalid action shape")
