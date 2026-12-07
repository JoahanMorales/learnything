"""Prices, caps and the rule-50 table. Prices were read on 2026-12-06 (plan.md §5); they are data, not secrets."""

DEFAULT_MODEL = "gpt-6-luna"

# USD per 1M tokens. `input` is fresh input; cached input is billed at `cached`.
PRICES = {
    "gpt-6-luna": {"input": 0.10, "cached": 0.01, "output": 0.50},
    "gpt-6.1-terra": {"input": 1.00, "cached": 0.05, "output": 5.00},
}

SEARCH_USD = 0.005          # Brave Search API: 5 USD per 1,000 requests
ROUTE_CAP_USD = 0.60        # spec O5: a route stops here whatever the command budget is
