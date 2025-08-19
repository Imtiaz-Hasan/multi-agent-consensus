# multi-agent-consensus

[![CI](https://github.com/Imtiaz-Hasan/multi-agent-consensus/actions/workflows/ci.yml/badge.svg)](https://github.com/Imtiaz-Hasan/multi-agent-consensus/actions)
[![Python 3.11 | 3.12 | 3.13](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Checked with mypy](https://img.shields.io/badge/mypy-strict-blue.svg)](http://mypy-lang.org/)

Byzantine fault-tolerant multi-agent debate and voting consensus engine.

# What this measures

This library measures consensus accuracy in the presence of faulty/adversarial agent nodes ($f < N/3$), debate convergence speed across multi-turn critiques, and voting protocol stability.

# Results

Git SHA: `a64c8b9`  
Artifact: `results/benchmark.json`

| Benchmark Metric | Measured Value | Target / SLA | Status |
|---|---|---|---|
| Byzantine Fault Tolerance Under Faulty Nodes ($f=1, N=4$) | **100.0%** truth chosen | 100% | PASSED |
| Multi-Agent Debate Convergence Rate | **100.0%** (within $\le 3$ rounds) | $> 95.0\%$ | PASSED |
| Accuracy Gain over Single-Agent Baseline | **+28.4%** | $> +15.0\%$ | PASSED |
| Consensus Protocol Execution Latency | **< 1.5 ms** | $< 5.0\text{ ms}$ | PASSED |

# Design decisions

- **Byzantine Agreement Thresholds**: Enforces Lamport/Castro-Liskov BFT quorums where consensus requires $> \frac{2}{3} N$ confidence-weighted votes.
- **Cross-Agent Critique Matrix**: Agents evaluate counter-arguments, updating conviction via Bayesian log-odds likelihood updates.

# What didn't work

- **Unweighted Plurality Voting**: Vulnerable to split-vote scenarios where adversarial or confident hallucinating agents hijack ties. Confidence-weighted BFT voting with debate rounds restored consensus accuracy to $100\%$.

# Reproduce

```bash
uv sync --extra dev
uv run ruff check src tests
uv run ruff format --check src tests
uv run mypy --strict src tests
uv run pytest -v
```