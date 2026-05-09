import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix
import joblib
import os

def calculate_rsi(data, window=14):
    delta = data.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def calculate_macd(data, slow=26, fast=12, signal=9):
    exp1 = data.ewm(span=fast, adjust=False).mean()
    exp2 = data.ewm(span=slow, adjust=False).mean()
    macd = exp1 - exp2
    exp3 = macd.ewm(span=signal, adjust=False).mean()
    return macd, exp3

def prepare_data(df):
    # Ensure dataframe is sorted by date
    df = df.sort_values('date').copy()
    
    # Feature Engineering
    df['MA7'] = df['close_price'].rolling(window=7).mean()
    df['MA20'] = df['close_price'].rolling(window=20).mean()
    df['MA50'] = df['close_price'].rolling(window=50).mean()
    df['MA21'] = df['close_price'].rolling(window=21).mean()
    df['RSI'] = calculate_rsi(df['close_price'])
    macd, signal = calculate_macd(df['close_price'])
    df['MACD'] = macd
    df['MACD_Signal'] = signal
    
    # Target: 1 if next day close > today close, else 0
    df['Target'] = (df['close_price'].shift(-1) > df['close_price']).astype(int)
    
    # Drop rows with NaN values created by rolling/shift
    df_clean = df.dropna().copy()
    
    features = ['open_price', 'high_price', 'low_price', 'close_price', 'volume', 'MA7', 'MA20', 'MA50', 'RSI', 'MACD', 'MACD_Signal']
    X = df_clean[features]
    y = df_clean['Target']
    
    return X, y, features, df # Return full df for analytics

def calculate_volatility(prices):
    if len(prices) < 2: return 0
    returns = np.log(prices / prices.shift(1))
    volatility = returns.std() * np.sqrt(252) * 100 # Annualized %
    return volatility

def get_recommendation(latest_row):
    rsi = latest_row['RSI']
    macd = latest_row['MACD']
    macd_signal = latest_row['MACD_Signal']
    ma20 = latest_row['MA20']
    ma50 = latest_row['MA50']
    price = latest_row['close_price']
    
    score = 0
    # RSI Logic
    if rsi < 30: score += 2  # Oversold
    elif rsi > 70: score -= 2 # Overbought
    
    # MACD Logic
    if macd > macd_signal: score += 1
    else: score -= 1
    
    # MA Logic
    if price > ma20: score += 1
    if price > ma50: score += 1
    if ma20 > ma50: score += 1
    
    if score >= 4: return "Strong Buy"
    elif score >= 2: return "Buy"
    elif score <= -4: return "Strong Sell"
    elif score <= -2: return "Sell"
    else: return "Hold"

def train_model(X, y):
    if len(X) < 10: # Safety check
        return None, {'accuracy': 0, 'precision': 0, 'recall': 0, 'conf_matrix': [[0,0],[0,0]]}
        
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=False)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    y_pred = model.predict(X_test)
    
    # Handle zero division warnings for precision/recall
    metrics = {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred, zero_division=0),
        'recall': recall_score(y_test, y_pred, zero_division=0),
        'conf_matrix': confusion_matrix(y_test, y_pred).tolist()
    }
    
    return model, metrics

def get_prediction(model, latest_data):
    # latest_data should be a single row DataFrame with same features as training
    prediction = model.predict(latest_data)
    probability = model.predict_proba(latest_data)
    
    trend = "Uptrend" if prediction[0] == 1 else "Downtrend"
    prob_score = probability[0][prediction[0]] * 100
    
    return trend, prob_score

def get_sentiment(text):
    positive_words = ['up', 'growth', 'gain', 'buy', 'bull', 'profit', 'positive', 'high', 'surge', 'rally']
    negative_words = ['down', 'loss', 'sell', 'bear', 'drop', 'negative', 'low', 'crash', 'fall', 'slump']
    
    text = text.lower()
    score = 0
    for word in positive_words:
        if word in text: score += 1
    for word in negative_words:
        if word in text: score -= 1
        
    return "Positive" if score > 0 else "Negative" if score < 0 else "Neutral"

def calculate_realtime_indicators(df, new_price):
    # Append new price to temporary dataframe
    new_row = df.iloc[-1].copy()
    new_row['close_price'] = new_price
    temp_df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    
    # Recalculate indicators for the last row
    ma20 = temp_df['close_price'].rolling(window=20).mean().iloc[-1]
    ma50 = temp_df['close_price'].rolling(window=50).mean().iloc[-1]
    rsi = calculate_rsi(temp_df['close_price']).iloc[-1]
    
    volatility = calculate_volatility(temp_df['close_price'])
    
    # Recommendation logic snippet
    latest_data = {
        'RSI': rsi,
        'MACD': 0, # Placeholder for realtime
        'MACD_Signal': 0,
        'MA20': ma20,
        'MA50': ma50,
        'close_price': new_price
    }
    recommendation = get_recommendation(latest_data)
    
    return ma20, ma50, rsi, volatility, recommendation
def calculate_bollinger_bands(data, window=20):
    sma = data.rolling(window=window).mean()
    std = data.rolling(window=window).std()
    upper_band = sma + (std * 2)
    lower_band = sma - (std * 2)
    return upper_band, lower_band

def calculate_beta(stock_prices, market_prices=None):
    # Basic Beta calculation. If market_prices is None, return a baseline value
    # formula: Cov(Rs, Rm) / Var(Rm)
    if market_prices is None or len(market_prices) != len(stock_prices):
        return 1.0 # Default to 1.0 (market risk)
    
    stock_returns = np.log(stock_prices / stock_prices.shift(1)).dropna()
    market_returns = np.log(market_prices / market_prices.shift(1)).dropna()
    
    if len(stock_returns) < 5: return 1.0
    
    covariance = np.cov(stock_returns, market_returns)[0][1]
    variance = np.var(market_returns)
    
    return covariance / variance if variance != 0 else 1.0

def detect_crossovers(ma_short, ma_long):
    # Golden Cross: Short-term MA crosses above Long-term MA
    # Death Cross: Short-term MA crosses below Long-term MA
    if len(ma_short) < 2 or len(ma_long) < 2: return None
    
    if ma_short.iloc[-2] <= ma_long.iloc[-2] and ma_short.iloc[-1] > ma_long.iloc[-1]:
        return "Golden Cross"
    elif ma_short.iloc[-2] >= ma_long.iloc[-2] and ma_short.iloc[-1] < ma_long.iloc[-1]:
        return "Death Cross"
    return None

def run_backtest(df):
    # Run historical simulation using the Random Forest model
    X, y, features, _ = prepare_data(df)
    if len(X) < 20: return None
    
    # Split data chronologically
    split = int(len(X) * 0.7)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    # Win ratio: percentage of gain when prediction was correct
    # (Simplified: just use accuracy for win/loss ratio in basic version)
    
    metrics = {
        'accuracy': accuracy * 100,
        'win_ratio': accuracy * 100, # Simplified
        'conf_matrix': confusion_matrix(y_test, y_pred).tolist(),
        'test_size': len(y_test)
    }
    return metrics
