# 📈 MacroLens 2.0

### Financial Intelligence. Smarter Research. Data-Driven Decisions.

**AI-Powered Financial Research & Market Intelligence Platform**

MacroLens 2.0 is an artificial intelligence platform designed to support financial research, market analysis and data-driven decision-making, with a primary focus on Canadian financial markets.

The platform integrates predictive analytics, financial natural language processing, experimental computer vision and AI system monitoring into a unified research environment.

**Developed by:** Abhishek Kumar  
**Institution:** Southern Alberta Institute of Technology (SAIT)  
**Program:** Integrated Artificial Intelligence  
**Project:** Applied AI Capstone  
**Year:** 2026

---

## 📌 Project Overview

Financial markets generate large volumes of structured and unstructured information. Understanding market trends, financial news and historical price movements can be challenging for individual investors and researchers.

MacroLens 2.0 explores how multiple artificial intelligence techniques can be combined to simplify financial research while maintaining transparency, reproducibility and responsible AI practices.

The platform is designed for research and educational purposes rather than automated investment recommendations.

---

## 🎯 Project Objectives

- Analyze historical financial market data.
- Generate statistical market forecasts.
- Evaluate forecasting performance against baseline models.
- Analyze financial text using transformer-based NLP.
- Explore computer vision applications in financial chart analysis.
- Monitor application health and data quality.
- Communicate prediction uncertainty.
- Provide an accessible financial research dashboard.

---

## 🚀 Core AI Modules

### 01 — Predictive Analytics & Forecasting

The forecasting module uses Holt's linear trend exponential smoothing to analyze historical market behaviour and generate future price estimates.

Features include:

- Historical market data analysis.
- Time-series forecasting.
- Chronological training and testing.
- Persistence baseline comparison.
- Forecast performance evaluation.
- Approximate prediction intervals.
- Interactive financial visualizations.

Forecasts represent statistical estimates rather than guaranteed future market movements.

### 02 — Financial Natural Language Processing

The financial sentiment module uses FinBERT, a transformer-based language model designed for financial text analysis.

Features include:

- Financial text sentiment classification.
- Positive, negative and neutral sentiment categories.
- Financial language interpretation.
- Sentiment-based research insights.

Sentiment classifications do not directly determine future stock prices.

### 03 — Financial Computer Vision

An experimental computer vision module explores the analysis of financial chart images using OpenCV.

Features include:

- Financial chart image processing.
- Visual feature extraction.
- Experimental chart inspection.
- Image-based financial research.

This module is exploratory and does not provide validated trading signals.

### 04 — AI Maintenance & System Monitoring

The system health module uses SQLite to support application monitoring and aggregate operational reporting.

Features include:

- Aggregate system health information.
- Application monitoring.
- Data availability awareness.
- Operational transparency.

Raw system logs and bulk refresh controls are not exposed through the public interface.

---

## 🌎 Market Coverage

MacroLens 2.0 primarily focuses on Canadian financial markets, including:

- Toronto Stock Exchange (TSX).
- TSX Venture Exchange (TSXV).
- Canadian publicly traded companies.
- Supported financial market instruments available through Yahoo Finance.

Market coverage and data availability depend on the underlying data provider.

---

## 🧠 Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web application |
| Yahoo Finance / yfinance | Historical financial market data |
| Pandas | Financial data processing |
| NumPy | Numerical analysis |
| Holt Exponential Smoothing | Time-series forecasting |
| FinBERT | Financial sentiment analysis |
| Transformers | NLP model integration |
| OpenCV | Experimental chart inspection |
| SQLite | System health monitoring |
| GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

---

## ⚙️ System Architecture

```text
Financial Research Inputs
           |
           v
    Data Processing
           |
           v
+-----------------------------+
| Predictive Analytics        |
| Financial NLP               |
| Computer Vision             |
| AI System Monitoring        |
+-----------------------------+
           |
           v
  Evaluation & Visualization
           |
           v
 MacroLens Research Dashboard
```

---

## 📊 Forecasting Methodology

MacroLens uses chronological evaluation to preserve the temporal structure of financial market data.

The forecasting workflow includes:

1. Historical market data retrieval.
2. Data preprocessing and validation.
3. Chronological training and testing.
4. Holt forecasting model implementation.
5. Persistence baseline comparison.
6. Forecast error evaluation.
7. Prediction interval estimation.
8. Interactive visualization.

Random data splitting is avoided in time-series evaluation to reduce the risk of future information leaking into training data.

---

## 📈 Model Evaluation

The forecasting evaluation framework considers the following metrics:

| Metric | Purpose |
|---|---|
| MAE | Measures average absolute forecasting error. |
| RMSE | Measures forecasting error with greater sensitivity to large deviations. |
| Persistence Baseline | Compares forecasting performance against a simple last-observation approach. |
| Prediction Intervals | Communicates approximate forecasting uncertainty. |

Prediction intervals are approximate and have not been statistically calibrated.

Model performance varies across financial instruments, historical periods and market conditions.

---

## 💻 Local Installation

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Launch the application

```bash
streamlit run streamlit_app.py
```

### Recommended Environment

- Python 3.11
- Internet connection for market data retrieval
- Sufficient memory for transformer model loading

The first FinBERT model load may require additional time and internet access.

---

## ☁️ Cloud Deployment

MacroLens 2.0 is configured for deployment through Streamlit Community Cloud.

| Configuration | Value |
|---|---|
| Platform | Streamlit Community Cloud |
| Branch | main |
| Entry Point | streamlit_app.py |
| Recommended Python | 3.11 |
| Market Data | Yahoo Finance |
| Database | SQLite |

Cloud resource limitations and external data availability may affect application performance.

Local SQLite database persistence is not guaranteed across cloud application restarts.

---

## 🌍 Potential Applications

- Canadian financial market research.
- Historical stock market analysis.
- Financial sentiment research.
- Forecasting model experimentation.
- Financial data visualization.
- Applied AI education.
- Financial technology research.

These are potential research applications, not validated commercial investment services.

---

## 🔐 Responsible AI & Governance

MacroLens emphasizes responsible financial AI through:

- Transparent forecasting methodology.
- Baseline model comparisons.
- Communication of prediction uncertainty.
- Awareness of data quality limitations.
- Responsible interpretation of sentiment classifications.
- Separation of research insights from investment recommendations.

Users should independently verify financial information before making financial decisions.

---

## ⚠️ Limitations

- Financial markets are inherently unpredictable.
- Historical performance does not guarantee future results.
- Forecasting models may struggle during unexpected market events.
- Prediction intervals are approximate and uncalibrated.
- Yahoo Finance availability may affect data retrieval.
- Financial sentiment models may misinterpret context.
- Computer vision analysis remains experimental.
- Cloud hosting resources may limit model performance.
- Local database persistence is not guaranteed.

MacroLens does not guarantee investment returns, forecasting accuracy or profitable trading decisions.

---

## 🔮 Future Development

- Expanded international market coverage.
- Additional forecasting model comparisons.
- Walk-forward validation.
- Portfolio risk analytics.
- Advanced financial news aggregation.
- Improved uncertainty calibration.
- Persistent cloud database integration.
- Automated model performance monitoring.
- Enhanced financial chart analysis.
- Explainable AI research.

These features represent future development opportunities and are not necessarily implemented in the current version.

---

## 👨‍💻 About the Developer

**Abhishek Kumar**

Applied AI and Data Science student at the Southern Alberta Institute of Technology, with interests in financial technology, machine learning, predictive analytics, natural language processing and computer vision.

### AI Project Portfolio

- **MacroLens 2.0:** Financial intelligence and predictive analytics.
- **LegalMind AI:** Legal contract intelligence and natural language processing.
- **RoadVision AI:** Road damage detection and infrastructure intelligence.

**GitHub:** https://github.com/abhi-on-git00

---

## 🙏 Acknowledgements

- Southern Alberta Institute of Technology (SAIT)
- Yahoo Finance
- Streamlit
- FinBERT research contributors
- OpenCV
- The open-source artificial intelligence community

---

## 📜 Disclaimer

MacroLens 2.0 is an academic research and educational platform. It does not provide financial, investment, tax or trading advice.

All forecasts, sentiment classifications and analytical outputs should be interpreted as experimental research information.

---

*MacroLens 2.0 — Exploring the intersection of artificial intelligence and financial intelligence.*

**SAIT Integrated Artificial Intelligence Capstone | 2026**
