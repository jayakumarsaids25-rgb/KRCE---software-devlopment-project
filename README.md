# ⚡ DevPulse — Software Development Productivity Analytics

A full-featured developer productivity analytics platform with beautiful UI, authentication, and AI-powered insights.

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10+ installed
- VS Code (recommended)

### 2. Setup

```bash
# Navigate to the project folder
cd devpulse

# Create a virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
devpulse/
├── app.py                  # Main entry point
├── requirements.txt        # Python dependencies
├── data/
│   └── users.json          # Auto-created user database
├── pages/
│   ├── signin.py           # Sign In page
│   ├── signup.py           # Sign Up page
│   └── dashboard.py        # Main analytics dashboard
└── utils/
    ├── auth.py             # Authentication logic
    ├── data.py             # Data generation & analysis
    ├── charts.py           # Plotly chart functions
    └── styles.py           # Global CSS styles
```

---

## ✨ Features

### 🔐 Authentication
- Beautiful Sign In & Sign Up pages
- Secure password hashing (SHA-256)
- Role-based user profiles
- Persistent user storage (JSON)

### 📊 Dashboard
- **KPI Cards** — Total commits, tasks, bugs fixed, productivity score, active developers
- **Trend Charts** — Weekly productivity trends over 90 days
- **Heatmap** — Productivity by day and week
- **Developer Leaderboard** — Ranked by productivity score

### 👤 Developer Analytics
- Per-developer commit timelines
- Multi-metric radar chart comparison
- Filterable by specific developers

### 🐛 Bug Analysis
- Bugs fixed vs bugs introduced
- Bug ratio analysis with health status
- Smart alerts for high-risk developers

### ⏱ Time & Effort
- Working hours violin plot distribution
- Average/peak hours per developer
- Overwork detection & warnings

### 🔮 Predictions
- Linear trend-based 4-week productivity forecast
- Confidence interval visualization
- AI-generated recommendations

---

## 🎨 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit + Custom CSS |
| Charts | Plotly (interactive) |
| Data | Pandas + NumPy |
| Auth | SHA-256 + JSON store |
| Fonts | Syne + Space Grotesk (Google Fonts) |

---

## 📝 Notes

- The app uses **synthetic data** generated on first load to simulate 8 developers over 90 days.
- User data is stored locally in `data/users.json`.
- To add your own data, modify `utils/data.py` to load from CSV/database instead.

---

## 🛠 VS Code Tips

1. Install the **Python** extension
2. Select the `venv` interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter"
3. Open integrated terminal: `` Ctrl+` ``
4. Run: `streamlit run app.py`
