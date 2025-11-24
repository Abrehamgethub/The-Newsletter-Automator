import sys
import os

# Ensure project root is on sys.path so we can import `agent` when running this file directly
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import agent


def test_pipeline_creates_newsletter():
    state = agent.newsletter_pipeline.run(topic="UnitTestTopic")
    assert isinstance(state, dict)
    assert "newsletter" in state
    newsletter = state["newsletter"]
    assert "Weekly Brief" in newsletter
    # The offline stub produces 3 stories with bullet lines starting '- Title:'
    assert newsletter.count("- Title:") == 3


if __name__ == "__main__":
    test_pipeline_creates_newsletter()
    print("OK: test_pipeline_creates_newsletter passed")
