# Makefile — the handful of verbs worth not retyping. The toolchain itself is
# `python3 -m wikikb <tool>`; this adds nothing on top of it and hides nothing behind it.
.PHONY: hooks unhooks l0 ci-probe ops-probe selftest build lint image tf-validate chart-lint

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

ops-probe:            ## the deploy layer's tests (no AWS, no cluster)
	$(PY) _meta/tests/ops_probe.py

image:                ## build the service image locally (code only — no vault, D-2)
	docker build -t wikikb:local .

tf-validate:          ## terraform validate; no init against a backend, no apply
	cd _meta/deploy/terraform && terraform init -backend=false -input=false >/dev/null && terraform validate

chart-lint:           ## helm lint with the required values filled by placeholders
	helm lint _meta/deploy/chart --set image.repository=x --set image.tag=v1 \
	  --set git.branch=REPLACE --set ingress.corpCidrs={10.0.0.0/8}
