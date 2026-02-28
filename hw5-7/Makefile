PY := .venv/bin/python
PIP := .venv/bin/pip

clear:
	rm -rf .venv

venv:
	python3.14 -m venv .venv

setup: venv
	${PIP} install -r src/requirements.txt

run: setup
	${PY} src/manage.py runserver

migrate: setup
	${PY} src/manage.py migrate

