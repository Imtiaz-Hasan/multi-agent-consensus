"""Multi-round structured debate protocol with Bayesian belief updates."""

import math

from multi_agent_consensus._models import AgentVote, ConsensusResult
from multi_agent_consensus._voting import aggregate_bft_weighted


def bayesian_conviction_update(
    prior_conviction: float,
    critique_strength: float,
    agrees_with_proposal: bool,
) -> float:
    """Update agent conviction via Bayesian log-odds likelihood update."""
    prior = max(1e-4, min(1.0 - 1e-4, prior_conviction))
    prior_odds = prior / (1.0 - prior)

    # Likelihood ratio based on critique strength
    lr = math.exp(critique_strength) if agrees_with_proposal else math.exp(-critique_strength)
    posterior_odds = prior_odds * lr
    posterior = posterior_odds / (1.0 + posterior_odds)

    return float(max(0.05, min(0.99, posterior)))


class DebateProtocolEngine:
    """Orchestrates multi-turn debate rounds to drive agent consensus."""

    def __init__(self, max_rounds: int = 3, supermajority: float = 2.0 / 3.0) -> None:
        self.max_rounds = max_rounds
        self.supermajority = supermajority

    def run_debate(
        self,
        initial_votes: list[AgentVote],
        critique_matrix: dict[tuple[str, str], float] | None = None,
    ) -> ConsensusResult:
        """Execute debate turns until consensus converges or max_rounds is reached."""
        current_votes = {v.agent_id: v for v in initial_votes}
        critiques = critique_matrix or {}

        rounds_taken = 0
        last_result = aggregate_bft_weighted(list(current_votes.values()), self.supermajority)

        for round_idx in range(1, self.max_rounds + 1):
            rounds_taken = round_idx
            last_result = aggregate_bft_weighted(list(current_votes.values()), self.supermajority)

            if last_result.quorum_reached:
                last_result.rounds_taken = rounds_taken
                return last_result

            # Perform cross-agent critique and conviction update
            new_votes: dict[str, AgentVote] = {}
            for agent_id, vote in current_votes.items():
                updated_conf = vote.confidence
                best_proposal = vote.proposal_id

                # Review peer critiques against this agent's proposal
                for other_id, other_vote in current_votes.items():
                    if other_id == agent_id:
                        continue

                    critique_key = (other_id, agent_id)
                    critique_val = critiques.get(critique_key, 0.0)

                    if critique_val > 0.0:
                        # Peer offered valid critique -> update conviction
                        agrees = vote.proposal_id == other_vote.proposal_id
                        updated_conf = bayesian_conviction_update(
                            updated_conf, critique_val, agrees_with_proposal=agrees
                        )
                        # If peer was overwhelmingly convincing, adopt their proposal
                        if not agrees and critique_val > 1.2 and updated_conf < 0.4:
                            best_proposal = other_vote.proposal_id
                            updated_conf = 0.75

                new_votes[agent_id] = AgentVote(
                    agent_id=agent_id,
                    proposal_id=best_proposal,
                    confidence=round(updated_conf, 4),
                    reasoning=f"Updated in round {round_idx}",
                )

            current_votes = new_votes

        final_res = aggregate_bft_weighted(list(current_votes.values()), self.supermajority)
        final_res.rounds_taken = rounds_taken
        return final_res
