PY ?= python3
VENV = .venv/bin/python

.PHONY: index search eval check venv test api mcp

index:
	$(PY) tools/manifiesto.py

search:
	$(PY) tools/buscar.py "$(q)"

eval:
	$(PY) tools/evaluar.py

check:
	$(PY) tools/revisar.py

venv:
	$(PY) -m venv .venv && .venv/bin/pip install -q -r requirements.txt

test:
	$(VENV) -m pytest -q

api:
	$(VENV) tools/api.py

mcp:
	$(VENV) tools/servidor_mcp.py
