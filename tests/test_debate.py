"""Tests for multi-round debate protocol and Bayesian belief updating."""

from multi_agent_consensus import (
    AgentVote,
    DebateProtocolEngine,
    bayesian_conviction_update,
)


def test_bayesian_conviction_update_monotonicity() -> None:
    """Verify conviction increases with positive critiques and decays with negative critiques."""
    prior = 0.5
    pos_updated = bayesian_conviction_update(
        prior, critique_strength=1.5, agrees_with_proposal=True
    )
    neg_updated = bayesian_conviction_update(
        prior, critique_strength=1.5, agrees_with_proposal=False
    )

    assert pos_updated > prior
    assert neg_updated < prior


def test_debate_convergence_gate() -> None:
    """KNOWN-ANSWER GATE: Structured debate converges to supermajority within <= 2 rounds."""
    engine = DebateProtocolEngine(max_rounds=3, supermajority=0.67)

    # Initial split: 2 for A, 2 for B
    initial_votes = [
        AgentVote(agent_id="agent_1", proposal_id="Option_A", confidence=0.55),
        AgentVote(agent_id="agent_2", proposal_id="Option_A", confidence=0.60),
        AgentVote(agent_id="agent_3", proposal_id="Option_B", confidence=0.50),
        AgentVote(agent_id="agent_4", proposal_id="Option_B", confidence=0.45),
    ]

    # Strong critique from agent_1 and agent_2 against Option_B
    critique_matrix = {
        ("agent_1", "agent_3"): 1.5,
        ("agent_2", "agent_4"): 1.6,
    }

    result = engine.run_debate(initial_votes, critique_matrix)

    assert result.winning_proposal_id == "Option_A"
    assert result.quorum_reached is True
    assert result.rounds_taken <= 2
