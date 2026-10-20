PY ?= python3

.PHONY: index search eval check

index:
	$(PY) tools/manifiesto.py

search:
	$(PY) tools/buscar.py "$(q)"

eval:
	$(PY) tools/evaluar.py

check:
	$(PY) tools/revisar.py
