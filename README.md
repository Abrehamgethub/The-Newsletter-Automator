# The Newsletter Automator

This repository contains a small demo `agent.py` that researches a topic and writes a short newsletter.

Features
- Offline-friendly defaults: the script runs with no external dependencies.
- Optional live integrations:
  - `SERPAPI_KEY` to fetch real articles from SerpAPI (https://serpapi.com/).
  - `BING_API_KEY` to fetch real articles from Bing News Search (Microsoft Cognitive Services).
  - `OPENAI_API_KEY` to use OpenAI for newsletter composition.

Quick start
1. (Optional) Create a virtual environment and activate it:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies (optional — only needed for live APIs):

```bash
pip install -r requirements.txt
```

3. Run the script with a topic:

```bash
python3 agent.py "AI Agents"
```

Web UI
------

Start a small web interface to enter a topic and view the generated newsletter:

1. Install dependencies (inside a venv recommended):

```bash
make install
```

2. Create `.env` from `.env.sample` and add any API keys you want to use.

3. Run the web app:

```bash
make run-web
```

Then open `http://127.0.0.1:5000` in your browser.

Docker
------

You can run the app in Docker (recommended for a consistent environment):

Build the image:

```bash
make docker-build
```

Run the container (reads `.env` if present):

```bash
make docker-run
```

Or use docker-compose for development (mounts the repo into the container):

```bash
make docker-up
```

The web UI will be available at `http://127.0.0.1:5000`.

License
-------

This project is released under the MIT License — see `LICENSE` for details.

Contributing
------------

See `CONTRIBUTING.md` for contribution guidelines, testing instructions, and notes about keeping API keys secret.

Environment variables
- `SERPAPI_KEY` — your SerpAPI key (optional). Preferred provider if present.
- `BING_API_KEY` — your Bing News Search key (optional). Used if `SERPAPI_KEY` is not present.
- `OPENAI_API_KEY` — your OpenAI API key (optional). If set and `openai` package is installed, the editor will call OpenAI to write the newsletter.
- `OPENAI_MODEL` — optional, the OpenAI model to use (default `gpt-4o-mini`).

Notes
- No credentials are included. If you provide keys via environment variables, the script will attempt live calls. If the calls fail or the keys are missing, the script falls back to offline stub data.
- If you want Google ADK integration instead, install the ADK and set up your environment; the script will prefer the ADK runner when it is available.

Want me to wire a different search provider (SerpAPI, Bing, etc.)? Tell me which one and I'll add it.
