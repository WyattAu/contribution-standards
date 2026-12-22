# contribution-standards: docs-repo verb subset (OMNI-CORE 2, mirroring pattern-standards)

VOICE ?= $(HOME)/dev/src/standards/scripts/voice-lint.py

.PHONY: help lint check ci

help:
	@echo "lint      - voice-lint --strict over all Markdown (SKIP when the standards canon is absent)"
	@echo "check     - scripts/check-canon.py: REQ resolution, ledger schema, Tier-1 oversight gate"
	@echo "ci        - lint + check (the gate CI mirrors)"

lint:
	@if [ -f "$(VOICE)" ]; then \
		python3 $(VOICE) --strict .; \
	else \
		echo "SKIP: voice-lint not found at $(VOICE)"; \
	fi

check:
	@python3 scripts/check-canon.py

ci: lint check
