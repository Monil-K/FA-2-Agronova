# AgroNova Smart Farming Assistant

Streamlit app for farmers in India, Ghana, and Canada. Enter the farm location, crop, growth stage, priority, and question. Gemini returns a short summary, numbered actions with reasons, and a field-specific verification step. Sample scenarios include source-based examples that can be opened without a key.

## Run locally

1. Create a virtual environment and install dependencies with `python -m pip install -r requirements.txt`.
2. Set `GEMINI_API_KEY` in the environment or in a local `.env` file. Use a key from [Google AI Studio](https://aistudio.google.com/app/apikey).
3. Run `python -m streamlit run app.py`.

The configurable default is [Gemini 3.1 Flash-Lite](https://aistudio.google.com/docs/models/gemini-3.1-flash-lite), using Gemini's REST API for structured generation. The assessment specifies the older Gemini 1.5 integration.

## Deploy and test

Push this directory's contents to a public GitHub repository. In Streamlit Community Cloud, select the repository, branch and `app.py`. In Advanced settings, set `GEMINI_API_KEY = "your-key"` under Secrets. [Streamlit deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) · [Secrets setup](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management)

Open the live URL on desktop and phone. Check blank input, a sample, a custom live request and the feedback form. Add the live URL and screenshots from both devices to this README for submission.

The app logs successful requests by country and model. It records checklist ratings in a local SQLite database without saving farm questions or generated advice. The Streamlit Cloud filesystem may reset on restart or redeploy.

## Model validation

[Validation checklist and six cases](VALIDATION.md)
