# Stock Market Trend Analysis System (Agentic Multimodal)

A sophisticated Django-based web application that predicts stock market trends using historical price data, real-time technical indicators, and news sentiment analysis.

## 🚀 Advanced Features (Phase 3)
- **Real-Time Polling**: Live stock prices fetched every 30 seconds via `yfinance` without page reloads.
- **Dynamic Charts**: Interactive Chart.js visualizations that append new data points in real-time.
- **Sentiment News Panel**: Real-time financial news integration with automated sentiment analysis (Positive/Negative/Neutral).
- **Multimodal Logic**: Combines numeric price data (OHLC) with textual sentiment and technical signals.
- **Recommendation Engine**: Intelligent scoring system based on RSI, MACD, and Moving Averages (MA20/50).
- **Investment Simulator**: Potential ROI and Profit/Loss calculator with dynamic inputs.
- **Export System**: Downloadable PDF stock analysis reports.

## 🧠 Methodology
This project implements a hybrid approach transitioning from traditional Machine Learning to **Agentic Workflows**:
- **Core Model**: Random Forest Classifier for trend detection.
- **Technical Indicators**: RSI, MACD, MA20, MA50, Bollingers.
- **Risk Analysis**: 252-day annualized price volatility meter.

## 🛠 Tech Stack
- **Backend**: Django 5.x (Python)
- **ML Pipeline**: Scikit-Learn, Pandas, NumPy, yfinance
- **Frontend**: Bootstrap 5, Chart.js, AJAX (Fetch API)
- **Documentation**: Professional Research Paper framing included.

## ⚙️ Setup Instructions
1. **Clone/Download** the project.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
4. **Create Superuser** (for Admin access):
   ```bash
   python manage.py createsuperuser
   ```
5. **Run the Server**:
   ```bash
   python manage.py runserver
   ```
6. **Access the App**: Open `http://127.0.0.1:8000/` in your browser.

## 📄 Documentation
For the full research abstract, methodology comparison, and system design, see:
- [research_explanation.md](./research_explanation.md)
- [walkthrough.md](file:///C:/Users/LENOVO/.gemini/antigravity/brain/a645838e-56ee-4b63-b631-ec4bc04f4c0b/walkthrough.md)
