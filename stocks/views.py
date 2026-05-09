import yfinance as yf
import pandas as pd
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import StockData, PortfolioItem
from django.db.models import Sum, F

@login_required
def dashboard(request):
    portfolio_items = PortfolioItem.objects.filter(user=request.user)
    
    # Get distinct symbols available for this user
    unique_symbols = StockData.objects.filter(user=request.user).values_list('symbol', flat=True).distinct()
    
    # Get the latest 10 records for each symbol
    recent_stocks = []
    for symbol in unique_symbols:
        recent_stocks.extend(list(StockData.objects.filter(user=request.user, symbol=symbol).order_by('-date')[:10]))
    
    # Sort the combined list by date descending
    stocks = sorted(recent_stocks, key=lambda x: x.date, reverse=True)

    
    portfolio_data = []
    total_investment = 0
    total_value = 0
    
    for item in portfolio_items:
        # Get latest price for each symbol
        latest_price_obj = StockData.objects.filter(symbol=item.symbol).order_by('-date').first()
        current_price = latest_price_obj.close_price if latest_price_obj else item.purchase_price
        
        current_value = item.quantity * current_price
        investment = item.quantity * item.purchase_price
        profit_loss = current_value - investment
        pl_percent = (profit_loss / investment * 100) if investment > 0 else 0
        
        total_investment += investment
        total_value += current_value
        
        portfolio_data.append({
            'id': item.id,
            'symbol': item.symbol,
            'qty': item.quantity,
            'purchase': item.purchase_price,
            'current': current_price,
            'value': current_value,
            'pl': profit_loss,
            'pl_percent': pl_percent
        })
    
    total_pl = total_value - total_investment
    overall_pl_percent = (total_pl / total_investment * 100) if total_investment > 0 else 0
    
    # Added Stock Screener Logic
    crossover_signals = []
    oversold_signals = []

    # Get unique symbols the user has data for
    unique_symbols = StockData.objects.filter(user=request.user).values_list('symbol', flat=True).distinct()
    
    for symbol in unique_symbols:
        symbol_data = StockData.objects.filter(user=request.user, symbol=symbol).order_by('date')
        if symbol_data.count() >= 50:
            df = pd.DataFrame(list(symbol_data.values()))
            from ml_module.model_utils import prepare_data, detect_crossovers
            try:
                # Use prepare_data to get indicators
                X, y, features, df_full = prepare_data(df)
                
                # Check for crossovers
                crossover = detect_crossovers(df_full['MA20'], df_full['MA50'])
                if crossover == "Golden Cross":
                    crossover_signals.append({'symbol': symbol, 'type': 'Golden Cross', 'price': df_full['close_price'].iloc[-1]})
                
                # Check for oversold (RSI < 30)
                current_rsi = df_full['RSI'].iloc[-1]
                if current_rsi < 30:
                    oversold_signals.append({'symbol': symbol, 'rsi': current_rsi, 'price': df_full['close_price'].iloc[-1]})
            except Exception as e:
                continue

    # Popular Symbols for Grouping
    us_stocks = [
        {'symbol': 'AAPL', 'name': 'Apple Inc.'}, {'symbol': 'MSFT', 'name': 'Microsoft'},
        {'symbol': 'GOOGL', 'name': 'Alphabet'}, {'symbol': 'AMZN', 'name': 'Amazon'},
        {'symbol': 'TSLA', 'name': 'Tesla'}, {'symbol': 'META', 'name': 'Meta'},
        {'symbol': 'NVDA', 'name': 'NVIDIA'}, {'symbol': 'NFLX', 'name': 'Netflix'},
        {'symbol': 'DIS', 'name': 'Disney'}, {'symbol': 'BA', 'name': 'Boeing'},
        {'symbol': 'V', 'name': 'Visa'}, {'symbol': 'WMT', 'name': 'Walmart'},
        {'symbol': 'KO', 'name': 'Coca-Cola'}, {'symbol': 'MCD', 'name': 'McDonalds'},
        {'symbol': 'INTC', 'name': 'Intel'}, {'symbol': 'AMD', 'name': 'AMD'}
    ]
    indian_stocks = [
        {'symbol': 'RELIANCE.NS', 'name': 'Reliance'}, {'symbol': 'TCS.NS', 'name': 'TCS'},
        {'symbol': 'HDFCBANK.NS', 'name': 'HDFC Bank'}, {'symbol': 'INFY.NS', 'name': 'Infosys'},
        {'symbol': 'ICICIBANK.NS', 'name': 'ICICI Bank'}, {'symbol': 'SBIN.NS', 'name': 'SBI'},
        {'symbol': 'TMPV.NS', 'name': 'Tata Motors'}, {'symbol': 'ITC.NS', 'name': 'ITC'},
        {'symbol': 'LT.NS', 'name': 'L&T'}, {'symbol': 'BHARTIARTL.NS', 'name': 'Airtel'},
        {'symbol': 'AXISBANK.NS', 'name': 'Axis Bank'}, {'symbol': 'MARUTI.NS', 'name': 'Maruti'},
        {'symbol': 'SUNPHARMA.NS', 'name': 'Sun Pharma'}, {'symbol': 'WIPRO.NS', 'name': 'Wipro'}
    ]
    cryptos = [
        {'symbol': 'BTC-USD', 'name': 'Bitcoin'}, {'symbol': 'ETH-USD', 'name': 'Ethereum'},
        {'symbol': 'SOL-USD', 'name': 'Solana'}, {'symbol': 'XRP-USD', 'name': 'XRP'},
        {'symbol': 'BNB-USD', 'name': 'Binance Coin'}, {'symbol': 'DOGE-USD', 'name': 'Dogecoin'},
        {'symbol': 'ADA-USD', 'name': 'Cardano'}, {'symbol': 'MATIC-USD', 'name': 'Polygon'}
    ]

    context = {
        'stocks': stocks,
        'portfolio': portfolio_data,
        'total_investment': total_investment,
        'total_value': total_value,
        'total_pl': total_pl,
        'total_pl_abs': abs(total_pl),
        'overall_pl_percent': overall_pl_percent,
        'overall_pl_percent_abs': abs(overall_pl_percent),
        'crossover_signals': crossover_signals,
        'oversold_signals': oversold_signals,
        'us_stocks': us_stocks,
        'indian_stocks': indian_stocks,
        'cryptos': cryptos,
        'unique_symbols': unique_symbols,
    }
    return render(request, 'stocks/dashboard.html', context)

@login_required
def add_to_portfolio(request):
    if request.method == 'POST':
        symbol = request.POST.get('symbol').upper()
        quantity = float(request.POST.get('quantity', 0))
        price = float(request.POST.get('price', 0))
        
        if quantity > 0 and price > 0:
            PortfolioItem.objects.create(
                user=request.user,
                symbol=symbol,
                quantity=quantity,
                purchase_price=price
            )
            messages.success(request, f"Added {symbol} to portfolio.")
        else:
            messages.error(request, "Invalid quantity or price.")
            
    return redirect('dashboard')

@login_required
def remove_from_portfolio(request, item_id):
    item = PortfolioItem.objects.filter(id=item_id, user=request.user).first()
    if item:
        symbol = item.symbol
        item.delete()
        messages.success(request, f"Removed {symbol} from portfolio.")
    return redirect('dashboard')

from django.db import transaction

@login_required
def fetch_stock_data(request):
    if request.method == 'POST':
        symbol = request.POST.get('symbol').upper()
        period = request.POST.get('period', '1y')
        
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            
            if hist.empty:
                messages.error(request, f"No data found for symbol {symbol}")
                return redirect('dashboard')
            
            # Save to DB - optimized with transaction
            with transaction.atomic():
                for date, row in hist.iterrows():
                    StockData.objects.update_or_create(
                        user=request.user,
                        symbol=symbol,
                        date=date.date(),
                        defaults={
                            'open_price': row['Open'],
                            'high_price': row['High'],
                            'low_price': row['Low'],
                            'close_price': row['Close'],
                            'adj_close': row.get('Adj Close', row['Close']),
                            'volume': int(row['Volume']),
                        }
                    )
            messages.success(request, f"Successfully fetched data for {symbol}")
        except Exception as e:
            messages.error(request, f"Error fetching data: {str(e)}")
            
    return redirect('dashboard')

@login_required
def upload_csv(request):
    if request.method == 'POST' and request.FILES.get('csv_file'):
        csv_file = request.FILES['csv_file']
        symbol = request.POST.get('symbol', 'UPLOADED').upper()
        
        try:
            df = pd.read_csv(csv_file)
            # Basic validation of columns
            required_cols = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume']
            if not all(col in df.columns for col in required_cols):
                messages.error(request, f"CSV must contain columns: {', '.join(required_cols)}")
                return redirect('dashboard')
            
            for _, row in df.iterrows():
                try:
                    date_val = pd.to_datetime(row['Date']).date()
                    StockData.objects.update_or_create(
                        user=request.user,
                        symbol=symbol,
                        date=date_val,
                        defaults={
                            'open_price': row['Open'],
                            'high_price': row['High'],
                            'low_price': row['Low'],
                            'close_price': row['Close'],
                            'adj_close': row.get('Adj Close', row['Close']),
                            'volume': int(row['Volume']),
                        }
                    )
                except Exception as row_error:
                    continue
            messages.success(request, f"Successfully uploaded CSV data for {symbol}")
        except Exception as e:
            messages.error(request, f"Error processing CSV: {str(e)}")
            
    return redirect('dashboard')
