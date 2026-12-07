"""Prices, caps and the rule-50 table. Prices were read on 2026-12-06 (plan.md §5); they are data, not secrets."""

DEFAULT_MODEL = "gpt-6-luna"

# USD per 1M tokens. `input` is fresh input; cached input is billed at `cached`.
PRICES = {
    "gpt-6-luna": {"input": 0.10, "cached": 0.01, "output": 0.50},
    "gpt-6.1-terra": {"input": 1.00, "cached": 0.05, "output": 5.00},
}

SEARCH_USD = 0.005          # Brave Search API: 5 USD per 1,000 requests
ROUTE_CAP_USD = 0.60        # spec O5: a route stops here whatever the command budget is

# Playbook rule 50: study time of a video is its measured duration times this factor.
STUDY_FACTOR = {"ver": 1.25, "hacer": 1.5}   # "hacer": the learner does what the video shows while it plays

# Playbook rule 50: minutes per unit of practice, (low, high). The model names the activity; the code sets the time.
PRACTICE_MINUTES = {
    "ejercicio_calculo": (10, 15),   # a book exercise with a calculation
    "laboratorio": (30, 60),         # an autograded problem, a lab, or a hands-on task of that size
    "instalar": (20, 30),            # installing a tool
    "cuenta": (10, 15),              # creating an account
    "persona": (30, 45),             # finding a person and doing the session
    "publicar": (20, 30),            # publishing something for the first time
}

FIT_LOW, FIT_HIGH, FIT_TARGET = 0.90, 1.00, 0.95   # rule 51: total hours within 90-100 % of the request
EXTENSA_WEEKS = 12                                 # rule 51: an open-ended request is capped at 12 weeks

MAX_OUTPUT_TOKENS = {"s2_outline": 6000, "s6_select": 800, "s8_practice": 2500}   # per call (plan.md §3)
QUERIES_PER_STEP = 2
RESULTS_PER_QUERY = 10
CANDIDATES_PER_STEP = 8
MAX_QUERY_CHARS = 120
FORMAT_DOMAINS = {"video": ["youtube.com"]}        # the baseline handles the video format only
HTTP_TIMEOUT = 20
HTTP_MAX_BYTES = 2_000_000
