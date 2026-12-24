# AI Job Alert — Offline Ranking

Ranks supplied fictional postings by skill match, freshness, and work-authorization eligibility. No live feeds, scraping, applications, or external AI.

## Run locally

Python 3.11+; standard library only.

```bash
python demo.py examples/fictional_input.json
python -m unittest discover -s tests -v
```

Fictional data only. This is a personal lab prototype, not a production integration. Extracted from the previously tested shared personal automation lab; see [source portfolio](https://github.com/sarvothamg/cloud-infrastructure-automation/tree/main/personal_ai_labs).
