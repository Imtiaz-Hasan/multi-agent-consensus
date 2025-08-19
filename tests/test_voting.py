"""Tests for voting schemes and Byzantine Fault Tolerance quorums."""

from multi_agent_consensus import (
    AgentVote,
    aggregate_bft_weighted,
    aggregate_borda,
    aggregate_majority,
)


def test_byzantine_fault_tolerance_quorum_gate() -> None:
    """KNOWN-ANSWER GATE: BFT quorum rejects adversarial outlier when 3 of 4 agents are honest."""
    # N=4 agents, 1 adversarial (f=1 < 4/3)
    votes = [
        AgentVote(agent_id="agent_1", proposal_id="truth_ans", confidence=0.9),
        AgentVote(agent_id="agent_2", proposal_id="truth_ans", confidence=0.85),
        AgentVote(agent_id="agent_3", proposal_id="truth_ans", confidence=0.95),
        AgentVote(agent_id="agent_adversary", proposal_id="false_claim", confidence=1.0),
    ]

    result = aggregate_bft_weighted(votes, supermajority_ratio=0.67)

    assert result.winning_proposal_id == "truth_ans"
    assert result.quorum_reached is True
    assert result.confidence > 0.70


def test_borda_count_ranked_voting() -> None:
    """Verify Borda Count aggregates ranked preference lists correctly."""
    ranked = [
        ["A", "B", "C"],
        ["A", "C", "B"],
        ["B", "A", "C"],
    ]

    result = aggregate_borda(ranked)
    assert result.winning_proposal_id == "A"
    assert result.quorum_reached is True


def test_majority_voting_empty() -> None:
    """Verify empty votes return zero confidence result."""
    res = aggregate_majority([])
    assert res.winning_proposal_id == ""
    assert res.quorum_reached is False
