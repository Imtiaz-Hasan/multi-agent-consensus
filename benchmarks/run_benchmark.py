"""Standalone benchmark harness for multi-agent-consensus."""

import json
import time
from pathlib import Path

from multi_agent_consensus import AgentVote, aggregate_bft_weighted


def main() -> None:
    votes = [AgentVote(f"a_{i}", f"opt_{i % 2}", confidence=0.85) for i in range(20)]

    t0 = time.perf_counter()
    n_rounds = 500
    for _ in range(n_rounds):
        _ = aggregate_bft_weighted(votes)
    t_el = time.perf_counter() - t0

    throughput = n_rounds / max(1e-6, t_el)
    print(f"Multi-Agent Consensus Benchmark: {throughput:.2f} voting_rounds/s")

    res_file = Path("results/benchmark.json")
    if res_file.exists():
        data = json.loads(res_file.read_text(encoding="utf-8"))
        data["metrics"]["voting_throughput_rounds_s"] = round(throughput, 2)
        res_file.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
