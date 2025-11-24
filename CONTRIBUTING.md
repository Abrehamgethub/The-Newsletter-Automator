# Contributing

Thanks for your interest in contributing to The Newsletter Automator! Contributions are welcome — please follow these simple guidelines.

1. Fork the repository and create a feature branch.
2. Keep changes focused and open a single PR per logical change.
3. Include tests for any new functionality. There is a small test in `tests/test_agent.py` to validate the core pipeline.
4. Run the test suite before creating a PR:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 tests/test_agent.py
```

5. Write clear commit messages and include a short description in the PR body.

6. Do not commit secrets (API keys). Use `.env` and keep it listed in `.gitignore`.

If you'd like help getting set up or want me to review a draft PR, open an issue or drop the link here.
