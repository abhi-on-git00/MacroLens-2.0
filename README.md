# MacroLens 2.0
AI-powered financial research platform for Canadian markets. SAIT Integrated Artificial Intelligence capstone, 2026.

## Run locally
Install dependencies with `pip install -r requirements.txt`, then run `streamlit run streamlit_app.py`.

## Modules
Holt forecasting with chronological evaluation and persistence baseline; FinBERT sentiment; experimental OpenCV chart inspection; aggregate SQLite system health.

## Deployment
Streamlit Community Cloud: main branch, entry point `streamlit_app.py`. Python 3.11 recommended. First model load requires internet and may be slow. Hosting resources and Yahoo Finance availability may limit operation. Local database is not guaranteed persistent. Public interface does not expose raw logs or bulk refresh. Research only, not investment advice. Prediction intervals are approximate and not calibrated.
