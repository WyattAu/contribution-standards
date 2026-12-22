# UPSTREAM-LEDGER

One row per upstream engagement (CONTRIBUTION-CORE §11). Update the
row, never add prose. Evidence paths are repro checkouts or incident
ids.

| repo | rung | artifact | oversight | status | evidence |
|---|---|---|---|---|---|
| quinn-rs/quinn | R0 | quinn#2991 diagnosis comment | agent-filed, reviewed 2026-11-07 | diagnosis-accepted | inc-quinn-2991-accept-gated-handshake |
| quinn-rs/quinn | R3 | quinn#2992 (Tier-1, opened without operator oversight) | violation: opened without oversight; incident inc-quinn-2992-agent-authored-pr-rejected | closed-with-lesson | inc-quinn-2992-agent-authored-pr-rejected |
| obi1kenobi/cargo-semver-checks | R3 | cargo-semver-checks#1780 | agent-filed, reviewed 2026-11-01 | open | /tmp/opencode (repro since pruned) |
| biomejs/biome | R1 | biome#12912 (markdown LaTeX false-positive) | agent-filed, reviewed 2026-11-07 | open | inc-biome-12912-latex-false-positive |
| oven-sh/bun | R1 | bun#48042 (workspace optional-dep resolution) | agent-filed, reviewed 2026-11-07 | open | inc-bun-48042-optional-dep-resolution |
| grafana/graphify | R3 | graphify#4694 | operator-approved 2026-11-01 | merged | 0.9.103 landed, authorship preserved; inc-graphify-4694-upstream-landing |
