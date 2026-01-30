PY := .venv/bin/python3
PIP := .venv/bin/pip3
TESTS := .venv/bin/pytest -v ./test_controllers.py

clear:
	rm -rf .venv

venv:
	python3 -m venv .venv

setup:
	${PIP} install -r requirements.txt

test:
	${TESTS}

run:
	${PY} server.py