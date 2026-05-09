from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .model_utils import (
    prepare_data, train_model, get_prediction, get_recommendation, 
    calculate_volatility, calculate_bollinger_bands, calculate_beta, 
    detect_crossovers, run_backtest
)
from .models import PredictionHistory
from django.contrib import messages
from django.http import HttpResponse
import pandas as pd
import json
import io
import traceback
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

@login_required
def predict_trend(request):
    """
    Fetches data from the database for the given symbol, trains the model,
    evaluates its accuracy, and generates a prediction based on the latest data point.
    """
    context = {}
    
    symbol = request.GET.get('symbol')
    if symbol:
        symbol = symbol.upper()
        from stocks.models import StockData
        try:
            qs = StockData.objects.filter(user=request.user, symbol=symbol).order_by('date')
            if qs.count() < 60:
                messages.error(request, f"Not enough historical data for {symbol}. Need at least 60 rows.")
                return redirect('dashboard')
                
            df = pd.DataFrame(list(qs.values('date', 'open_price', 'high_price', 'low_price', 'close_price', 'volume')))
            df['date'] = pd.to_datetime(df['date'])
                
            # Process Data & Train Model
            X, y, features, df_full = prepare_data(df)
            model, metrics = train_model(X, y)
            
            if model is None:
                messages.error(request, "Could not train model with provided data.")
                return redirect('predict_trend')
                
            latest_row = X.iloc[[-1]]
            trend, probability = get_prediction(model, latest_row)
            
            # Professional Analytics & Features
            latest_data_point = df_full.iloc[-1]
            recommendation = get_recommendation(latest_data_point)
            volatility = calculate_volatility(df_full['close_price'])
            
            upper, lower = calculate_bollinger_bands(df_full['close_price'])
            df_full['BB_Upper'] = upper
            df_full['BB_Lower'] = lower
            
            crossover = detect_crossovers(df_full['MA20'], df_full['MA50'])
            beta = calculate_beta(df_full['close_price'])
            
            risk_level = "Low" if volatility < 15 else "Medium" if volatility < 30 else "High"
            
            # Save History
            PredictionHistory.objects.get_or_create(
                user=request.user,
                symbol=symbol,
                predicted_trend=trend,
                confidence=probability,
                recommendation=recommendation,
                risk_level=risk_level
            )
            
            chart_data = {
                'dates': df_full['date'].apply(lambda x: x.strftime('%Y-%m-%d')).tolist(),
                'prices': df_full['close_price'].tolist(),
                'ma20': df_full['MA20'].fillna(0).tolist(),
                'ma50': df_full['MA50'].fillna(0).tolist(),
                'rsi': df_full['RSI'].fillna(50).tolist(),
                'bb_upper': df_full['BB_Upper'].fillna(0).tolist(),
                'bb_lower': df_full['BB_Lower'].fillna(0).tolist(),
            }
            
            context = {
                'symbol': symbol,
                'trend': trend,
                'probability': probability,
                'metrics': metrics,
                'recommendation': recommendation,
                'volatility': volatility,
                'risk_level': risk_level,
                'chart_data': json.dumps(chart_data),
                'crossover': crossover,
                'beta': beta,
                'data_loaded': True,
                'rows_processed': len(df_full)
            }
            
            messages.success(request, f"Successfully processed {len(df_full)} records for {symbol}.")
            
        except Exception as e:
            messages.error(request, f"Error processing file: {str(e)}")
            print(traceback.format_exc())
            return redirect('dashboard')
            
    else:
        # Redirect to dashboard if no symbol is provided
        return redirect('dashboard')
        
    return render(request, 'ml_module/prediction.html', context)


@login_required
def backtest_view(request, symbol):
    try:
        from stocks.models import StockData
        symbol = symbol.upper()
        qs = StockData.objects.filter(user=request.user, symbol=symbol).order_by('date')
        
        if qs.count() < 60:
            messages.error(request, f"Not enough historical data for {symbol} to run backtest. Need at least 60 rows.")
            return redirect('dashboard')
            
        df = pd.DataFrame(list(qs.values('date', 'open_price', 'high_price', 'low_price', 'close_price', 'volume')))
        df['date'] = pd.to_datetime(df['date'])
        
        backtest_results = run_backtest(df)
        
        if not backtest_results:
            messages.error(request, "Backtest failed on this dataset.")
            return redirect('dashboard')
        
        backtest_results['loss_ratio'] = 100 - backtest_results.get('win_ratio', 0)
            
        return render(request, 'ml_module/backtest.html', {
            'symbol': symbol,
            'results': backtest_results,
            'data_loaded': True
        })
        
    except Exception as e:
        messages.error(request, f"Error running backtest: {str(e)}")
        print(traceback.format_exc())
        return redirect('dashboard')


@login_required
def prediction_history(request):
    history = PredictionHistory.objects.filter(user=request.user).order_by('-date')
    return render(request, 'ml_module/history.html', {'history': history})


@login_required
def export_pdf_report(request, symbol):
    # For a dataset-based project, generating PDF live might require caching the dataset or generating it immediately after prediction.
    # We will disable this specific historic PDF fetch from DB to avoid errors, 
    # and return a simple stub since historic DB access is removed.
    return HttpResponse("PDF Export feature requires active session data in the offline version.")
