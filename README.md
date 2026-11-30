# VaR Change Detection & Breach Attribution Engine

## Objective

Detect VaR breaches, calculate VaR changes, identify breaching desks and trades, and enrich the uploaded file.

## Input

Daily trading file containing:

- Trades
- Desk VaR
- Desk Capital
- Desk VaR Limit

## Output

Enriched Excel report with:

- Trade Delta
- Desk Delta
- Capital Change
- Breach Flag
- Trade Rank
- Breach Attribution %

## Run

python src/main.py