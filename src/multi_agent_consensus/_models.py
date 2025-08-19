"""Data models and consensus results for multi-agent debate protocols."""

from dataclasses import dataclass, field
from enum import StrEnum


class VotingScheme(StrEnum):
    """Supported consensus voting aggregation mechanisms."""

    MAJORITY = "MAJORITY"
    BORDA_COUNT = "BORDA_COUNT"
    BFT_WEIGHTED = "BFT_WEIGHTED"


@dataclass(frozen=True)
class AgentVote:
    """Individual agent vote proposal with subjective confidence score."""

    agent_id: str
    proposal_id: str
    confidence: float = 1.0
    reasoning: str = ""

    def __post_init__(self) -> None:
        if not (0.0 <= self.confidence <= 1.0):
            raise ValueError("Confidence score must be in [0.0, 1.0]")


@dataclass(frozen=True)
class DebateMessage:
    """Debate exchange contribution with critique target and Bayesian conviction."""

    round_num: int
    agent_id: str
    proposal_id: str
    critique_target_agent: str | None = None
    critique_validity_score: float = 0.0
    argument: str = ""
    conviction: float = 0.5


@dataclass
class ConsensusResult:
    """Outcome of multi-agent voting and debate consensus."""

    winning_proposal_id: str
    confidence: float
    quorum_reached: bool
    total_votes: int
    vote_distribution: dict[str, float] = field(default_factory=dict)
    rounds_taken: int = 1
