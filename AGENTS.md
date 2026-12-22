# AGENTS.md - contribution-standards canon

1. `CONTRIBUTION-CORE.md` is the canon. Changes are ADR-gated: add
   `docs/adr/NNNN-*.md` for any rule change, and bump the status stamp
   date.
2. `docs/UPSTREAM-LEDGER.md` is append-and-update: one row per
   engagement, no prose paragraphs. Run `make check` after editing.
3. Never edit the projection (`standards-dist/skills/contribution-standards`)
   by hand; rerun `standards-dist/build.sh` instead (SC-11).
4. Gates: `make ci` (voice-lint strict + check-canon) must pass before
   push. The canon obeys its own canon: rejections become incident
   records in estate-registries (EP-5), never paragraphs here.
5. No em-dashes anywhere in this repo (DOC-STYLE §1).
