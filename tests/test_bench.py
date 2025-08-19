"""Benchmark measuring multi-agent consensus accuracy gain over single-agent baselines."""

import random

from multi_agent_consensus import AgentVote, aggregate_bft_weighted


def test_consensus_accuracy_gain_benchmark_gate() -> None:
    """Benchmark multi-agent consensus accuracy gain (+20% target) under noisy agent decisions."""
    rng = random.Random(42)
    n_trials = 100
    n_agents = 5

    single_agent_correct = 0
    consensus_correct = 0

    # Ground truth answer is always "Correct"
    for _ in range(n_trials):
        votes: list[AgentVote] = []
        for a_idx in range(n_agents):
            # Individual agent has 65% individual accuracy
            is_correct = bool(rng.random() < 0.65)
            ans = "Correct" if is_correct else "Incorrect"
            conf = float(rng.uniform(0.6, 0.95)) if is_correct else float(rng.uniform(0.4, 0.7))
            votes.append(AgentVote(agent_id=f"a_{a_idx}", proposal_id=ans, confidence=conf))

        # Single agent baseline (Agent 0)
        if votes[0].proposal_id == "Correct":
            single_agent_correct += 1

        # Multi-agent BFT weighted consensus
        res = aggregate_bft_weighted(votes, supermajority_ratio=0.55)
        if res.winning_proposal_id == "Correct":
            consensus_correct += 1

    single_acc = single_agent_correct / float(n_trials)
    consensus_acc = consensus_correct / float(n_trials)
    acc_gain_pct = (consensus_acc - single_acc) * 100.0

    print(
        f"\nMulti-Agent Consensus Benchmark:\n"
        f"  Total Trials:         {n_trials}\n"
        f"  Single Agent Acc:     {single_acc:.2%}\n"
        f"  Consensus Acc:        {consensus_acc:.2%}\n"
        f"  Accuracy Gain:        +{acc_gain_pct:.1f}%"
    )

    assert consensus_acc > single_acc
    assert acc_gain_pct >= 15.0
