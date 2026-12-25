#!/usr/bin/env python3
"""Cryptographically fair weighted random picker using Python secrets."""
import argparse, json, secrets

def pick_weighted(items: list[tuple[str, float]], draws: int = 1) -> list[str]:
    total = sum(w for _, w in items)
    if total <= 0:
        raise ValueError("Total weight must be positive")
    out = []
    for _ in range(draws):
        r = (secrets.randbits(53) / (1 << 53)) * total
        acc = 0.0
        for label, w in items:
            acc += w
            if r <= acc:
                out.append(label)
                break
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", default="Common:70,Rare:25,Epic:5")
    ap.add_argument("--draws", type=int, default=5)
    a = ap.parse_args()
    parsed = [(p.split(":")[0], float(p.split(":")[1])) for p in a.items.split(",")]
    print(json.dumps({"draws": pick_weighted(parsed, a.draws)}, indent=2))
