install:
	pip install -r requirements.txt

format:
	black .

lint:
	ruff check .

test:
	pytest