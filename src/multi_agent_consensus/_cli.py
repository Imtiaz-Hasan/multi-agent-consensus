"""Command line interface for multi-agent-consensus."""

import argparse
import sys
from collections.abc import Sequence

from multi_agent_consensus import AgentVote, aggregate_bft_weighted


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="agent-consensus", description="Multi-agent voting consensus CLI."
    )
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    vote_parser = subparsers.add_parser("vote", help="Run BFT weighted voting round")
    vote_parser.add_argument("--proposal", type=str, default="Plan_Alpha", help="Proposal choice")

    args = parser.parse_args(argv)
    if not args.command or args.command != "vote":
        parser.print_help()
        return 1

    votes = [AgentVote(f"agent_{i}", args.proposal, confidence=0.9) for i in range(4)]
    res = aggregate_bft_weighted(votes)

    print("--- Consensus Outcome ---")
    print(f"Winner:         {res.winning_proposal_id}")
    print(f"Quorum Reached: {res.quorum_reached}")
    print(f"Confidence:     {res.confidence:.2%}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
