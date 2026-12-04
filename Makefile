.PHONY: quick check
quick:
	python3 tools/check.py
check: quick
	python3 reference/check_contracts.py
	python3 tools/mutations.py

.PHONY: github-check
github-check:
	python3 tools/github_check.py

.PHONY: github-audit
github-audit:
	python3 tools/github_audit.py

.PHONY: pilot-check pilot-report
pilot-check:
	python3 tools/pilot.py check
	python3 -m unittest discover -s tests -p test_pilot.py
pilot-report:
	python3 tools/pilot.py report
