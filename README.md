# AgroNova Smart Farming Assistant

CRS Artificial Intelligence · Generative AI · Formative Assessment 2

AgroNova takes a farmer's location, crop, crop stage, soil type, month or season, farming preferences and question. It presents a short summary, numbered actions with reasons and a local check. Its pilot covers India, Ghana and Canada.

| Submission item | Status |
| --- | --- |
| Python Streamlit app | Implemented |
| Six source-checked field examples | Available in the app and [validation evidence](evidence/validation.md) |
| Gemini API integration | Configured for a local key or Streamlit Secrets |
| Live Gemini calls and before/after review | Six-case baseline vs. optimized comparison completed (`12/12` `ok` on `gemini-3.5-flash-lite`); see [validation evidence](evidence/validation.md) |
| Public GitHub repository and Streamlit Cloud URL | Pending publication |
| Desktop and mobile browser screenshots | Pending a running local or public app |

## Run locally

Use Python 3.12 for local and Cloud deployment.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
python -m streamlit run app.py
```

Open the URL Streamlit prints. On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` and use `Copy-Item .env.example .env`, or run directly with `.venv\Scripts\python.exe -m streamlit run app.py`.

Choose any button under **Field examples** to test the interface before adding a key. For live Gemini, enter a valid Google AI Studio key as `GEMINI_API_KEY` in the private local `.env` file (keep any placeholder-only values in `.env.example` before pushing to a public repository), then rerun or refresh AgroNova. Load a sample into the form and select **Get farm advice** to send a real request. The advice panel labels sample and live answers and shows the question each answer used. If you change the field details after loading an example, edit the question too. **Clear question** keeps the other field inputs. The sidebar provides a simple-language toggle, temperature and maximum action steps for live requests. Use **Session history** there to revisit the last 12 answers. Each answer can be downloaded as text.

The brief specifies Gemini 1.5 and `google-generativeai`. The app defaults to Google's [Gemini 3.5 Flash-Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite) and uses the [Gemini REST API](https://ai.google.dev/api/generate-content) through Requests because Gemini 1.5 is retired. Set `GEMINI_MODEL` to override the default with a structured-output-capable model that the key can access.

## Run the live model comparison

```bash
python validate.py --case IN-01
python validate.py --case IN-01 --temperature 0.3 --max-steps 4
python validate.py
```

The first command smoke-tests one case at the default settings (`temperature = 1.0`, `max-steps = 4`, `--simple-language`). The second tests parameter tuning on that case, and the third runs up to twelve calls (one `baseline` and one `optimized` request per case across all six cases in `cases.json`). To compare temperatures, run `validate.py` at two `--temperature` values while keeping other settings fixed. Each run saves raw responses, formatted optimized answers, model versions, `run.json`, and `review.csv` under the ignored `validation-runs/` directory. Use the [review criteria](evidence/validation.md) to score each successful response against its agricultural source, record observed before/after changes, and publish only the reviewed evidence.

## Deploy on Streamlit Community Cloud

1. Push this project to a public GitHub repository. Include `app.py`, `requirements.txt`, the helper modules (`farming.py`, `pilot.py`, `settings.py`), `cases.json`, `validate.py`, `.streamlit/config.toml`, `README.md`, `VALIDATION.md`, and `evidence/`. Keep `.env` local and ensure `.env.example` does not contain a real API key.
2. In [Streamlit Community Cloud](https://share.streamlit.io/), choose **Create app**, select the repository and branch, and set the entry point to `app.py`.
3. Open **Advanced settings**, set Python to 3.12, and enter the following under **Secrets** using the actual key. See [Streamlit's instructions](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management).

   ```toml
   GEMINI_API_KEY = "replace-with-your-key"
   GEMINI_MODEL = "gemini-3.5-flash-lite"
   ```

4. Open the generated public URL in a signed-out browser. Test one live answer and submit feedback. Repeat on a phone in another browser and check form layout, response readability, source links and feedback submission.
5. Add the public URL and embed two real screenshots here (`evidence/desktop.png` and `evidence/mobile.png`) after deployment. Capture the submitted form and visible Gemini result without showing secrets. Record browser, device, and outcome in [evidence/validation.md](evidence/validation.md).

## Pilot activity

The dashboard counts sample and Gemini answers separately and shows Gemini errors, average successful response time and average checklist score by country. The pandas dashboard shows completed Gemini queries, sample opens, API errors, thumbs counts and optional checklist scores. Feedback comments stay in the app instance's SQLite database and are not shown in the public dashboard or sent to Gemini. Cloud resets or redeployments may clear this database. Field details go to Gemini on live requests. The app keeps answers and their field context in the browser session and leaves them out of the usage log.
