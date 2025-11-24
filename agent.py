"""
Local-friendly version of the AutoBrief example.

This file attempts to import the Google ADK types. If those are
unavailable, it provides lightweight local fallbacks so you can run
`python agent.py "your topic"` and get a simple sample newsletter.

The local stubs intentionally keep behavior simple and offline.
"""

import sys
import os
from typing import List

import json

MODEL_ID = os.environ.get("MODEL_ID", "local-stub-model")

# Optional external libraries (used when corresponding API keys are provided)
try:
    import requests
except Exception:
    requests = None

try:
    import openai
except Exception:
    openai = None

try:
    from serpapi import GoogleSearch as SerpapiClient
except Exception:
    SerpapiClient = None


class Tool:
    def __init__(self, google_search=None):
        self.google_search = google_search


class GoogleSearch:
    def __init__(self):
        pass


class LlmAgent:
    def __init__(self, name: str, model: str = MODEL_ID, description: str = "", tools: List[Tool] = None, instruction: str = "", output_key: str = None):
        self.name = name
        self.model = model
        self.description = description
        self.tools = tools or []
        self.instruction = instruction
        self.output_key = output_key

    def run(self, topic: str = None, state: dict = None):
        """Run the agent. The researcher produces fake news data, the editor formats it."""
        state = state or {}
        if self.name.lower().startswith("newsresearcher"):
            t = topic or "General"
            # Prefer SerpAPI if available, otherwise try Bing News Search, then fall back offline
            serpapi_key = os.environ.get("SERPAPI_KEY")
            bing_key = os.environ.get("BING_API_KEY")
            if serpapi_key:
                # Prefer the serpapi client if available
                if SerpapiClient:
                    try:
                        client = SerpapiClient({"q": t, "engine": "google", "api_key": serpapi_key, "num": 3})
                        data = client.get_dict()
                        articles = []
                        for a in data.get("news_results", [])[:3]:
                            articles.append({
                                "title": a.get("title"),
                                "summary": a.get("snippet") or a.get("title"),
                                "date": a.get("published_date", ""),
                                "url": a.get("link")
                            })
                        if not articles:
                            for a in data.get("organic_results", [])[:3]:
                                articles.append({
                                    "title": a.get("title"),
                                    "summary": a.get("snippet", ""),
                                    "date": "",
                                    "url": a.get("link", "")
                                })

                        if articles:
                            stories = []
                            for a in articles:
                                stories.append({
                                    "title": a.get("title", "(no title)"),
                                    "summary": a.get("summary", "(no description)"),
                                    "date": a.get("date", ""),
                                    "url": a.get("url", "")
                                })
                            news_data = "\n\n".join([f"Title: {s['title']}\nSummary: {s['summary']}\nDate: {s['date']}\nURL: {s['url']}" for s in stories])
                            state[self.output_key or "news_data"] = news_data
                            return state
                    except Exception as e:
                        state["_serpapi_error"] = str(e)
                elif requests:
                    try:
                        params = {
                            "engine": "google",
                            "q": t,
                            "api_key": serpapi_key,
                            "num": 3,
                        }
                        resp = requests.get("https://serpapi.com/search", params=params, timeout=10)
                        resp.raise_for_status()
                        data = resp.json()
                        # SerpAPI may return news results under 'news_results' or web under 'organic_results'
                        articles = []
                        if "news_results" in data:
                            for a in data.get("news_results", [])[:3]:
                                articles.append({
                                    "title": a.get("title"),
                                    "summary": a.get("snippet") or a.get("title"),
                                    "date": a.get("published_date", ""),
                                    "url": a.get("link")
                                })
                        else:
                            for a in data.get("organic_results", [])[:3]:
                                articles.append({
                                    "title": a.get("title"),
                                    "summary": a.get("snippet", ""),
                                    "date": "",
                                    "url": a.get("link", "")
                                })

                        if articles:
                            stories = []
                            for a in articles:
                                stories.append({
                                    "title": a.get("title", "(no title)"),
                                    "summary": a.get("summary", "(no description)"),
                                    "date": a.get("date", ""),
                                    "url": a.get("url", "")
                                })
                            news_data = "\n\n".join([f"Title: {s['title']}\nSummary: {s['summary']}\nDate: {s['date']}\nURL: {s['url']}" for s in stories])
                            state[self.output_key or "news_data"] = news_data
                            return state
                    except Exception as e:
                        state["_serpapi_error"] = str(e)

            if bing_key and requests:
                try:
                    headers = {"Ocp-Apim-Subscription-Key": bing_key}
                    params = {"q": t, "count": 3}
                    resp = requests.get("https://api.bing.microsoft.com/v7.0/news/search", params=params, headers=headers, timeout=10)
                    resp.raise_for_status()
                    data = resp.json()
                    articles = data.get("value", [])[:3]
                    if articles:
                        stories = []
                        for a in articles:
                            stories.append({
                                "title": a.get("name", "(no title)"),
                                "summary": a.get("description", "(no description)"),
                                "date": a.get("datePublished", ""),
                                "url": a.get("url", "")
                            })
                        news_data = "\n\n".join([f"Title: {s['title']}\nSummary: {s['summary']}\nDate: {s['date']}\nURL: {s['url']}" for s in stories])
                        state[self.output_key or "news_data"] = news_data
                        return state
                except Exception as e:
                    state["_bing_error"] = str(e)

            # Offline fallback: Produce 3 fake but relevant stories based on topic
            stories = []
            for i in range(1, 4):
                stories.append({
                    "title": f"{t} update #{i}",
                    "summary": f"Key development {i} related to {t}.",
                    "date": "2025-11-24",
                    "url": f"https://example.com/{t.replace(' ', '_')}/{i}"
                })
            news_data = "\n\n".join([f"Title: {s['title']}\nSummary: {s['summary']}\nDate: {s['date']}\nURL: {s['url']}" for s in stories])
            state[self.output_key or "news_data"] = news_data
            return state

        elif self.name.lower().startswith("newslettereditor"):
            # Read briefing and produce a newsletter string
            briefing = state.get("news_data", "No briefing available.")

            # If OPENAI_API_KEY present and openai lib available, use it to generate
            openai_key = os.environ.get("OPENAI_API_KEY")
            if openai_key and openai:
                try:
                    openai.api_key = openai_key
                    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
                    prompt = f"You are an editor. Create a newsletter from the briefing below.\n\nBriefing:\n{briefing}\n\nFormat: headline, executive summary (2-3 sentences), deep dive bullets."
                    resp = openai.ChatCompletion.create(
                        model=model,
                        messages=[{"role": "system", "content": "You are a professional Editor-in-Chief."},
                                  {"role": "user", "content": prompt}],
                        max_tokens=600,
                        temperature=0.7,
                    )
                    text = resp.choices[0].message.content.strip()
                    state["newsletter"] = text
                    return state
                except Exception as e:
                    state["_openai_error"] = str(e)

            # Offline/simple formatting fallback
            headline = f"Weekly Brief: {topic or 'Top Stories'}"
            exec_summary = "An executive summary of the top developments this week."
            deep_dive = []
            # Parse the briefing into bullets
            for block in briefing.split("\n\n"):
                first_line = block.splitlines()[0] if block else ""
                deep_dive.append(f"- {first_line}")

            newsletter = []
            newsletter.append(f"# {headline}")
            newsletter.append("\n**Executive Summary:**")
            newsletter.append(exec_summary)
            newsletter.append("\n**Deep Dive:**")
            newsletter.extend(deep_dive)
            output = "\n\n".join(newsletter)
            state["newsletter"] = output
            return state


class SequentialAgent:
    def __init__(self, name: str, description: str = "", sub_agents: List[LlmAgent] = None):
        self.name = name
        self.description = description
        self.sub_agents = sub_agents or []

    def run(self, topic: str = None):
        state = {}
        for agent in self.sub_agents:
            state = agent.run(topic=topic, state=state) or state
        return state


# Build the pipeline using the local-friendly classes
researcher_agent = LlmAgent(
    name="NewsResearcher",
    model=MODEL_ID,
    description="Finds the latest news on a specific topic.",
    tools=[Tool(google_search=GoogleSearch())],
    instruction="""
    You are an expert news researcher.
    1. Search for the latest and most significant news about the user's topic.
    2. Select the top 3 most relevant stories from credible sources.
    3. Summarize the key facts, dates, and figures for each story.
    4. Provide the source URL for each story.
    """,
    output_key="news_data"
)

editor_agent = LlmAgent(
    name="NewsletterEditor",
    model=MODEL_ID,
    description="Writes a professional newsletter.",
    instruction="""
    You are a professional Editor-in-Chief.

    Use the briefing to write a polished, engaging weekly newsletter.
    """
)

newsletter_pipeline = SequentialAgent(
    name="AutoBrief_Pipeline",
    description="Research and write a newsletter on any topic.",
    sub_agents=[researcher_agent, editor_agent]
)


def run_locally(topic: str):
    print(f"📰 Running local AutoBrief for topic: {topic}\n")
    state = newsletter_pipeline.run(topic=topic)
    print(state.get("newsletter", "(no newsletter produced)"))


if __name__ == "__main__":
    # If the Google ADK runner exists, prefer it. Otherwise run local flow.
    try:
        from google.adk.runners import run_agent_locally  # type: ignore
        # If import succeeds, attempt to use the ADK runner with the pipeline.
        print("ADK runner detected — launching via `run_agent_locally`.")
        run_agent_locally(newsletter_pipeline)
    except Exception:
        # Fallback: simple command-line runner
        if len(sys.argv) > 1:
            topic = " ".join(sys.argv[1:])
        else:
            topic = input("📰 AutoBrief is ready! Enter a topic (e.g., 'AI Agents'): ")
        run_locally(topic)