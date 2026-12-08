.PHONY: install run

install:
	pip install -r requirements.txt

run:
	uvicorn serving.app.main:app --reload
