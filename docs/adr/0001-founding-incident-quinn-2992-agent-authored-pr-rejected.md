# ADR-0001: the human-oversight gate, from the quinn#2992 rejection

Status: ACCEPTED, 2026-12-22

## Context

On 2026-11-07 the estate diagnosed quinn-rs/quinn#2991 (in-process
loopback handshake timeout) and opened quinn#2992: a warn-once
diagnostic plus docs, authored and pushed end to end by an agent on
WyattAu/quinn. Maintainer djc closed it the same day:

> As explained earlier in the issue you filed and in `CONTRIBUTING.md`,
> we don't accept changes that don't seem to have had human oversight.
> It's also not obvious to me that we should add runtime overhead for a
> single user whose agent didn't understand the API.

Two findings: (a) high-reputation repositories gate on who sent the
change, not only on what the change does; (b) a code PR is a
commitment act the receiving project judges as much as the diff. The
diagnosis comment on the same issue (#2991) was accepted without
pushback: rung matters as much as provenance.

## Decision

CONTRIBUTION-CORE §4 (REQ-C2): for Tier-1 repositories the operator
approves the exact final text and patch; the agent prepares, the
operator sends. Oversight is recorded per engagement in
`docs/UPSTREAM-LEDGER.md` and mechanically checked by
`scripts/check-canon.py`.

## Consequences

- Upstream engagements carry an `oversight` column from day one.
- Tier-1 is defined by stars and governance dependence, not by mood.
- Agent-authored Tier-2 work continues, reviewed post-hoc.
- The rejection cost is bounded: one closed PR, one incident record,
  one canon. The reply slot stays empty (REQ-C6: never argue).
