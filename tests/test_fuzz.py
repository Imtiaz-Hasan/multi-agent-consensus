"""Hypothesis property-based fuzz tests for multi-agent-consensus."""

from hypothesis import given, settings
from hypothesis import strategies as st

from multi_agent_consensus import AgentVote, aggregate_bft_weighted


@settings(max_examples=25)
@given(st.floats(min_value=0.1, max_value=1.0), st.floats(min_value=0.1, max_value=1.0))
def test_consensus_confidence_normalized(c1: float, c2: float) -> None:
    """Verify consensus confidence score is bounded in [0.0, 1.0]."""
    votes = [AgentVote("a1", "opt_A", confidence=c1), AgentVote("a2", "opt_B", confidence=c2)]
    res = aggregate_bft_weighted(votes)
    assert 0.0 <= res.confidence <= 1.0
