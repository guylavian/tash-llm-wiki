# Makefile — the handful of verbs worth not retyping. The toolchain itself is
# `python3 -m wikikb <tool>`; this adds nothing on top of it and hides nothing behind it.
.PHONY: hooks unhooks l0 ci-probe selftest build lint

PY ?= python3
export PYTHONPATH := _meta

hooks:                ## install the local gate mirror (convenience — CI is the enforcement)
	git config core.hooksPath _meta/hooks
	@chmod +x _meta/hooks/*
	@echo "core.hooksPath -> _meta/hooks (commit-msg, pre-commit, post-commit)"
	@echo "hooks are per-clone and bypassable with --no-verify; SPEC-ci CI-15 is explicit that"
	@echo "they mirror the gate rather than being it."

unhooks:              ## back out of the above
	git config --unset core.hooksPath || true

l0:                   ## the whole every-PR gate, exactly as CI runs it
	$(PY) -m wikikb.ci l0

ci-probe:             ## the gate's own tests
	$(PY) _meta/tests/ci_probe.py

selftest:
	$(PY) _meta/tests/selftest.py

build:
	$(PY) -m wikikb build

lint:
	$(PY) -m wikikb lint --strict
