from __future__ import annotations

from tendon_rl_env import TendonDrivenHandEnv


def main() -> None:
    env = TendonDrivenHandEnv()
    observation, info = env.reset(seed=7)
    print("Initial observation shape:", observation.shape)
    print("Initial info:", info)

    total_reward = 0.0
    for step in range(25):
        action = env.sample_action()
        observation, reward, terminated, truncated, info = env.step(action)
        total_reward += reward
        print(f"[{step:02d}] reward={reward:.4f} terminated={terminated} truncated={truncated}")
        print("     ", env.render())
        if terminated or truncated:
            break

    print("Total reward:", round(total_reward, 4))
    print("Final info:", info)


if __name__ == "__main__":
    main()
