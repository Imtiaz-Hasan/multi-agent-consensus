# CONSTITUTION v2 — multi-agent-consensus

NON-NEGOTIABLES
- NEVER write a number into README, docs, comments, or commit messages that was
  not produced by a script in this repo. Every number traces to a committed
  artifact under results/ containing git SHA and UTC timestamp.
- If a value has not been directly measured, write "not measured" — never estimate
  or state a theoretical bound as fact.
- Public API in __init__.py, everything else strictly private with leading underscores.
- Every function with types, every branch tested, every external failure covered.
- Fully typed with mypy --strict passing with zero ignores.
