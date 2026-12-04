# GitHub Actions CI Lab

Automated Python compilation checks and unit tests using GitHub Actions.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m compileall -q calculator.py
python -m pytest -v
```

CI runs on pushes and pull requests to main and manual dispatch. Check the Actions tab for results. No cloud credentials are required.
