"""Voting aggregation algorithms: Simple Majority, Borda Count, and BFT Weighted Quorum."""

from collections import defaultdict
from collections.abc import Sequence

from multi_agent_consensus._models import AgentVote, ConsensusResult


def aggregate_majority(votes: Sequence[AgentVote]) -> ConsensusResult:
    """Aggregate votes using standard plurality/majority rule."""
    if not votes:
        return ConsensusResult(
            winning_proposal_id="",
            confidence=0.0,
            quorum_reached=False,
            total_votes=0,
        )

    tally: dict[str, float] = defaultdict(float)
    for v in votes:
        tally[v.proposal_id] += 1.0

    ranked = sorted(tally.items(), key=lambda x: x[1], reverse=True)
    winner, win_count = ranked[0]
    total = len(votes)
    conf = win_count / float(total)

    return ConsensusResult(
        winning_proposal_id=winner,
        confidence=round(conf, 4),
        quorum_reached=(win_count > total / 2.0),
        total_votes=total,
        vote_distribution=dict(tally),
    )


def aggregate_borda(ranked_preferences: Sequence[Sequence[str]]) -> ConsensusResult:
    """Aggregate ranked preferences using Borda Count scoring."""
    if not ranked_preferences:
        return ConsensusResult(
            winning_proposal_id="",
            confidence=0.0,
            quorum_reached=False,
            total_votes=0,
        )

    tally: dict[str, float] = defaultdict(float)
    for rank_list in ranked_preferences:
        n_items = len(rank_list)
        for rank_idx, proposal_id in enumerate(rank_list):
            points = n_items - 1 - rank_idx
            tally[proposal_id] += float(points)

    ranked = sorted(tally.items(), key=lambda x: x[1], reverse=True)
    winner, win_points = ranked[0]
    total_points = sum(tally.values())
    conf = win_points / max(1e-12, total_points)

    return ConsensusResult(
        winning_proposal_id=winner,
        confidence=round(conf, 4),
        quorum_reached=True,
        total_votes=len(ranked_preferences),
        vote_distribution=dict(tally),
    )


def aggregate_bft_weighted(
    votes: Sequence[AgentVote],
    supermajority_ratio: float = 2.0 / 3.0,
) -> ConsensusResult:
    """Aggregate confidence-weighted votes enforcing Byzantine Fault Tolerant (> 2/3) quorums."""
    if not votes:
        return ConsensusResult(
            winning_proposal_id="",
            confidence=0.0,
            quorum_reached=False,
            total_votes=0,
        )

    total_weight = sum(v.confidence for v in votes)
    weighted_tally: dict[str, float] = defaultdict(float)
    count_tally: dict[str, int] = defaultdict(int)

    for v in votes:
        weighted_tally[v.proposal_id] += v.confidence
        count_tally[v.proposal_id] += 1

    ranked = sorted(weighted_tally.items(), key=lambda x: x[1], reverse=True)
    winner, win_weight = ranked[0]
    total_n = len(votes)

    conf = win_weight / max(1e-12, total_weight)
    win_count = count_tally[winner]

    # BFT requirement: both weighted share and absolute count meet supermajority
    quorum_met = (conf >= supermajority_ratio) and (win_count >= (2 * total_n // 3))

    return ConsensusResult(
        winning_proposal_id=winner,
        confidence=round(conf, 4),
        quorum_reached=quorum_met,
        total_votes=total_n,
        vote_distribution={k: round(w, 4) for k, w in weighted_tally.items()},
    )
