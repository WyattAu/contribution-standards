# contribution-standards

The WyattAu canon for contributing to repositories outside the estate:
how work is chosen, evidenced, gated, shipped, and closed. Canon of
record: `CONTRIBUTION-CORE.md`. Projection: the `contribution-standards`
skill, built by `standards-dist/build.sh`, rev-pinned per SC-11.

## Quick links

| What | Where |
|---|---|
| Normative canon | [CONTRIBUTION-CORE.md](CONTRIBUTION-CORE.md) |
| Live engagements | [docs/UPSTREAM-LEDGER.md](docs/UPSTREAM-LEDGER.md) |
| Founding incident | [docs/adr/0001-founding-incident-quinn-2992-agent-authored-pr-rejected.md](docs/adr/0001-founding-incident-quinn-2992-agent-authored-pr-rejected.md) |
| Gate | `make ci` (voice-lint + check-canon), mirrored by `.github/workflows/ci.yml` |

## Adopting

Agents: load the `contribution-standards` skill when any task touches a
repository outside `github.com/WyattAu`. The skill carries this canon
as a vendored reference; never hand-edit the projection (SC-11).

Operators: the REQ-C2 gate is yours. Tier-1 public text is sent by you,
not for you.
