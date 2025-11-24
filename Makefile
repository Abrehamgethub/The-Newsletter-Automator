# Makefile for The-Newsletter-Automator
VENV=.venv
PYTHON=${VENV}/bin/python
PIP=${VENV}/bin/pip

.PHONY: install run test clean

install:
	python3 -m venv ${VENV}
	${PIP} install --upgrade pip
	${PIP} install -r requirements.txt

run:
	${PYTHON} agent.py

run-topic:
	# Usage: make run-topic TOPIC="AI Agents"
	${PYTHON} agent.py "${TOPIC}"

test:
	# Run the simple test script
	${PYTHON} tests/test_agent.py

clean:
	rm -rf ${VENV} __pycache__ .pytest_cache

run-web:
	# Run the small Flask web UI
	FLASK_APP=webapp.py ${PYTHON} -m flask run --host=127.0.0.1 --port=5000

docker-build:
	# Build the Docker image
	docker build -t newsletter-automator:latest .

docker-run:
	# Run the container (reads .env if present)
	docker run --rm -p 5000:5000 --env-file .env newsletter-automator:latest

docker-up:
	# Run with docker-compose (recommended for development)
	docker-compose up --build
