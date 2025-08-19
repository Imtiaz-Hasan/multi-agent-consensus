# Contributing Guidelines

Thank you for your interest in contributing to this project! We welcome contributions from the community.

## Development Setup

1. **Install Prerequisites**:
   - Python >= 3.11
   - `uv` package manager (`pip install uv` or `cargo install uv`)

2. **Clone & Setup Environment**:
   ```bash
   git clone https://github.com/Imtiaz-Hasan/multi-agent-consensus.git
   cd multi-agent-consensus
   uv sync --extra dev
   ```

3. **Pre-commit Hooks**:
   ```bash
   uv run pre-commit install
   ```

## Code Quality Standards

Every submission must strictly adhere to the project constitution:
- **Strict Typing**: All code must pass `uv run mypy --strict` with zero ignores.
- **Linting & Formatting**: Clean code formatting via `uv run ruff check --fix` and `uv run ruff format`.
- **Test Coverage**: Comprehensive unit tests covering all edge cases via `uv run pytest -v`.
- **Benchmarking**: Benchmark metrics must be measured and verifiable via `uv run python benchmarks/run_benchmark.py`.

## Pull Request Process

1. Fork the repository and create a descriptive feature branch (`feat/issue-name` or `fix/bug-name`).
2. Implement your changes following standard design patterns with complete docstrings.
3. Run all validation checks:
   ```bash
   make all
   ```
4. Submit a Pull Request targeting the `main` branch with a thorough explanation of changes.
