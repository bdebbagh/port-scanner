VENV := env
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

.PHONY: setup run run-syn clean help

help:
	@echo "Available targets:"
	@echo "  make setup            Create venv and install dependencies"
	@echo "  make run IP=<ip>      Run connect scan (e.g. make run IP=127.0.0.1 PORTS=1-1024)"
	@echo "  make run-syn IP=<ip>  Run SYN scan with sudo (e.g. make run-syn IP=127.0.0.1 PORTS=1-1024)"
	@echo "  make clean            Remove venv and cache files"

setup:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

run:
	$(PYTHON) main.py $(IP) --ports $(PORTS)

run-syn:
	sudo $(PYTHON) main.py $(IP) --ports $(PORTS) --syn

clean:
	rm -rf $(VENV) .vscode
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec sudo rm -rf {} +
