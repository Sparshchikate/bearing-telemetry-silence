import json
import sys
from pathlib import Path

EXPECTED = {
    "B-101": "intentional_silence",
    "B-102": "missing_diagnostic_evidence",
    "B-103": "intentional_silence",
    "B-104": "missing_diagnostic_evidence",
}

def main(output_path: str, reward_path: str = "/logs/verifier/reward.txt") -> int:
    p = Path(output_path)
    reward = 0
    if p.exists():
        try:
            data = json.loads(p.read_text())
            if all(data.get(k) == v for k, v in EXPECTED.items()):
                reward = 1
        except Exception:
            reward = 0

    rp = Path(reward_path)
    rp.parent.mkdir(parents=True, exist_ok=True)
    rp.write_text(f"{reward}\n")
    print(f"reward={reward}")
    return 0 if reward == 1 else 1

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(1)
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "/logs/verifier/reward.txt"))
