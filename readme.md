# NeuraHeal

NeuraHeal is an ML-powered self-healing server monitoring system that continuously tracks CPU, memory, and error metrics across servers, detects anomalous behavior using Isolation Forest, predicts emerging risks, and autonomously executes corrective actions — eliminating manual incident response and reducing downtime through intelligent automation.

## Features

- Real-time server metrics monitoring (CPU, Memory, Error rate) for 4+ servers
- ML-based anomaly detection using Isolation Forest algorithm
- Risk prediction engine with weighted scoring and linear trend analysis
- Automated self-healing actions (scale CPU, restart services, restart processes)
- Dual-engine architecture for comparing normal vs failure-injected behavior
- Live Flask web dashboard with Chart.js visualizations
- Light/Dark mode toggle with burgundy theme
- REST API endpoints for all monitoring operations
- Failure injection mode for testing healing engine accuracy
- Alert cooldown mechanism to prevent alert fatigue
- Incident and risk logging as JSONL for audit trails
- Comprehensive report generation with charts and CSV exports
- PyQt5 desktop UI alternative

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│  Web App     │────▶│  Monitoring  │────▶│  ML Engine    │
│  (Flask)     │     │  Engine      │     │  (Isolation   │
│              │     │              │     │   Forest)     │
├─────────────┤     ├──────────────┤     ├──────────────┤
│  Landing    │     │  Generate    │     │  Anomaly     │
│  Page       │     │  Metrics     │     │  Detection   │
│  Dashboard  │     │  Update Hist │     │  Risk Score  │
│  REST API   │     │  Healing     │     │  Trend       │
└─────────────┘     └──────────────┘     └──────────────┘
```

## Tech Stack

### Backend
- Flask (REST API + Web Server)

### Frontend
- Chart.js
- HTML/CSS/JavaScript
- PyQt5 (Desktop UI alternative)

### Database
- JSONL (Log storage)
- CSV (Report exports)

### AI/ML
- scikit-learn (Isolation Forest)

## Project Structure

```
auto-healing-ai/
├── app.py                  # CLI entry point
├── config.py               # Central configuration
├── engine.py               # Core engine
├── engine_inject.py        # Failure injection engine
├── risk_prediction.py      # Risk scoring
├── risk_utils.py           # Utility functions
├── web_app.py              # Flask web server
├── requirements.txt        # Dependencies
├── templates/              # HTML templates
│   ├── landing.html        # Landing page
│   └── dashboard.html      # Live dashboard
├── ui/                     # PyQt5 desktop UI
├── tests/                  # Pytest test suite
├── logs/                   # Incident & risk logs
└── reports/                # Generated reports
```

## Installation

### Clone Repository

```bash
git clone https://github.com/sathvikagudise/auto-healing-ai.git
cd auto-healing-ai
```

### Create Virtual Environment

```bash
python -m venv venv
.\venv\Scripts\activate    # Windows
source venv/bin/activate   # Linux / macOS
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Web Dashboard

```bash
python web_app.py
```

Open http://127.0.0.1:5000 in your browser.

## Results

- 4 servers continuously monitored across CPU, Memory, and Error dimensions
- Isolation Forest detects behavioral anomalies even without threshold breaches
- Risk scoring predicts Medium/High risk levels with weighted metric analysis
- Healing actions trigger automatically on threshold breaches
- Auto-monitoring runs at configurable intervals (default 2s)

## Screenshots

![Landing Page](https://via.placeholder.com/800x450?text=Landing+Page)
![Dashboard](https://via.placeholder.com/800x450?text=Live+Dashboard)

## Future Improvements

- Real server integration (SSH/prometheus)
- Email/Slack alert integrations
- More ML models (LSTM for time-series prediction)
- Persistent database (SQLite/PostgreSQL)
- Docker containerization
- Multi-user authentication
- Grafana dashboard support

---
author: gudise sathvika
linkedin: linkedin.com/in/sathvikayadav
github: github.com/sathvikagudise
email: sathvikayadav3@gmail.com
