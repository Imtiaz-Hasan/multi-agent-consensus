"""multi-agent-consensus: Byzantine fault-tolerant multi-agent debate and voting engine."""

from multi_agent_consensus._debate import (
    DebateProtocolEngine,
    bayesian_conviction_update,
)
from multi_agent_consensus._models import (
    AgentVote,
    ConsensusResult,
    DebateMessage,
    VotingScheme,
)
from multi_agent_consensus._voting import (
    aggregate_bft_weighted,
    aggregate_borda,
    aggregate_majority,
)

__all__ = [
    "AgentVote",
    "ConsensusResult",
    "DebateMessage",
    "DebateProtocolEngine",
    "VotingScheme",
    "aggregate_bft_weighted",
    "aggregate_borda",
    "aggregate_majority",
    "bayesian_conviction_update",
]

__version__ = "0.1.0"
