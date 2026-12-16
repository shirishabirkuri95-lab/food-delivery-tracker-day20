# Food Delivery Tracker - Day 20

## How to Run - One Command
pip install -r requirements.txt
pytest --cov=tracker --cov-report=html
python eda.py

## Task 1 - pytest
- 6 tests: empty, duplicates, missing, late, summary, negative
- Coverage >85%, Edge cases covered

## Task 2 - Pandas EDA
- Messy 40000 records, clean nulls, group by city
- Writes output/eda_summary.json with timing

## Trade-offs
- Pandas fast for 40k, for >1M need chunking
- Pytest good for unit, integration test needed for API
