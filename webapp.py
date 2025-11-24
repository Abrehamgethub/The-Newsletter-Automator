from flask import Flask, render_template, request, redirect, url_for
import os

# Import the existing pipeline from agent.py
import agent

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    newsletter = None
    topic = ''
    error = None
    if request.method == 'POST':
        topic = request.form.get('topic', '').strip()
        if not topic:
            error = 'Please enter a topic.'
        else:
            try:
                state = agent.newsletter_pipeline.run(topic=topic)
                newsletter = state.get('newsletter')
                # include any provider errors for debugging
                provider_errors = {k: v for k, v in state.items() if k.startswith('_')}
            except Exception as e:
                error = f'Error generating newsletter: {e}'
                provider_errors = {"exception": str(e)}
            else:
                if provider_errors:
                    # If provider errors exist, attach them to error for display
                    error = '\n'.join([f"{k}: {v}" for k, v in provider_errors.items()])
    return render_template('index.html', newsletter=newsletter, topic=topic, error=error)


if __name__ == '__main__':
    # Allow running the app with `python webapp.py`
    app.run(host='127.0.0.1', port=5000, debug=True)
