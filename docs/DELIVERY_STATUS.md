# Delivery status and scope reconciliation

| Roadmap item | State |
|---|---|
| A–C planning/setup | Implemented repository structure, goal, architecture, setup; team ownership still to assign. |
| D–F data/database | Source register, aliases, sample catalog, staged importer, SQLite + optional Mongo; original datasets not downloaded or merged; no expert-reviewed Ayurveda. |
| G–I API/core/frontend | Implemented locally runnable React/FastAPI flows and API tests. |
| J ML | Regression trained and compared on artificial data; property model comparison not deployed; image recognition not implemented. |
| K traditional features | Demo questionnaire, deterministic score, meal rule checker; no expert validation or automatic allergy screening. |
| L RAG | Local retrieval and opt-in Gemini REST implementation; optional LangChain multilingual path untested; tool-backed nutrition/pair facts; full agent tools for profile/inventory/shelf predictions not implemented. |
| M reminders | Calculated on demand from entered dates; scheduled notification delivery not implemented. |
| N testing | 8 API tests passed in Python 3.13 environment; browser DOM smoke tests through test bridge; no external user testing. |
| O validation | Experimental metrics documented; no doctor review, no clinical claims, no real lab measurements. |
| P deployment | Docker/Compose/CI templates; no live deployment, no remote GitHub upload; Docker and Mongo untested here. |
| Q report | Architecture, source log, comparison, status and benchmark snapshots; formal academic report still to review and adapt. |
| R placement | README, screenshots, actual test metrics and task plan; students must learn and contribute before using resume claims. |

## Team ownership suggestion (confirm with your guide)
- Data/ML: audited dataset mapping, grouped experiments, reproducibility.
- Backend: authentication, Mongo storage, API contracts, security tests.
- Frontend: UI, usability, mobile accessibility and state flows.
- RAG/QA: evidence corpus, independent evaluation, deployment and documentation. Rotate reviews so each member understands whole project.

## Important limitations
The original proposal's electrochemical and visual fusion is not fulfilled by a webcam, Gemini image prompt or temperature-humidity estimate. A separately collected and calibrated sensor dataset is required. No clinical or laboratory safety label may be shown based solely on app output. The app is a research prototype; not a validated consumer product. Data used in the demo is deliberately marked illustrative. The default React assets are legacy due to offline package constraints; the npm upgrade path is provided. The backend is not production-hardened; local use only until security and privacy review.
