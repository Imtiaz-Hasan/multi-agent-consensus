"""Quickstart demonstration of Byzantine Fault-Tolerant consensus and structured debate."""

from multi_agent_consensus import AgentVote, aggregate_bft_weighted


def main() -> None:
    # 4 Agents: 3 honest proposing Option A, 1 Byzantine adversary proposing Option B
    votes = [
        AgentVote(agent_id="agent_1", proposal_id="Option_A", confidence=0.9),
        AgentVote(agent_id="agent_2", proposal_id="Option_A", confidence=0.85),
        AgentVote(agent_id="agent_3", proposal_id="Option_A", confidence=0.92),
        AgentVote(agent_id="adversary", proposal_id="Option_B", confidence=0.99),
    ]

    result = aggregate_bft_weighted(votes, supermajority_ratio=0.667)
    print("--- BFT Multi-Agent Consensus ---")
    print(f"Selected Decision: {result.winning_proposal_id}")
    print(f"Confidence Mass:   {result.confidence:.2%}")
    print(f"Quorum Reached:    {result.quorum_reached}")


if __name__ == "__main__":
    main()
