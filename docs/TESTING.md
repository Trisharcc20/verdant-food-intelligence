# Test evidence

- `python -m pytest -q tests`: 8 passed, Python 3.13.5, FastAPI 0.128.2, scikit-learn 1.8.0, XGBoost 3.1.3. One XGBoost interpreter shutdown destructor warning appeared after tests; the assertions passed. Dependency constraints permit Python 3.11/3.12; those versions were not tested here.
- `node --check frontend/app.js`: syntax check passed with Node 22.
- Browser smoke tests: Chromium with a test bridge forwarding frontend fetch calls to actual local FastAPI. Direct localhost navigation blocked by environment administrator policy. Verified dashboard render, 24 catalog records, meal pairing selection and results. Additional flows are covered by API tests. Screenshots are from the bridged application, not mock design images.
- Live Gemini, MongoDB, Docker, React 18 upgrade, optional LangChain downloads, and public hosting were not tested because the environment had no outbound network/key/service access. Perform those integration checks locally before public use.
