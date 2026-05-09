import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_table_data(document, title, description, headers, data):
    document.add_heading(title, level=2)
    document.add_paragraph(description)
    
    table = document.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    
    # Add headers
    hdr_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        # Make header bold
        for paragraph in hdr_cells[i].paragraphs:
            for run in paragraph.runs:
                run.font.bold = True
                
    # Add data rows
    for row_data in data:
        row_cells = table.add_row().cells
        for i, item in enumerate(row_data):
            row_cells[i].text = str(item)
            
    document.add_paragraph() # Add some space

document = Document()
document.add_heading('Stock Market Prediction - Database Design', 0)

headers = ['Column Name', 'Data Type', 'Constraint / Key', 'Description']

# User Table
user_data = [
    ['id', 'Integer', 'Primary Key, Auto-increment', 'Unique ID for the user'],
    ['username', 'Varchar(150)', 'Unique, Not Null', 'Chosen username for login'],
    ['password', 'Varchar(128)', 'Not Null', 'Hashed password'],
    ['email', 'Varchar(254)', 'Not Null', "User's email address"],
    ['first_name', 'Varchar(150)', 'Optional', "User's first name"],
    ['last_name', 'Varchar(150)', 'Optional', "User's last name"],
    ['date_joined', 'Datetime', 'Not Null', 'Date when the account was created'],
]
add_table_data(document, '1. Table: User (Default Django Auth Table)', 'Stores registered users\' information.', headers, user_data)

# StockData Table
stock_data = [
    ['id', 'Integer', 'Primary Key, Auto-increment', 'Unique ID for the record'],
    ['user_id', 'Integer', 'Foreign Key (User.id)', 'Links to the User who saved it'],
    ['symbol', 'Varchar(10)', 'Not Null', 'Stock ticker symbol (e.g., AAPL)'],
    ['date', 'Date', 'Not Null', 'Date of the stock data'],
    ['open_price', 'Float', 'Not Null', 'Opening price of the stock'],
    ['high_price', 'Float', 'Not Null', 'Highest price of the day'],
    ['low_price', 'Float', 'Not Null', 'Lowest price of the day'],
    ['close_price', 'Float', 'Not Null', 'Closing price of the stock'],
    ['adj_close', 'Float', 'Not Null', 'Adjusted closing price'],
    ['volume', 'BigInteger', 'Not Null', 'Number of shares traded'],
]
add_table_data(document, '2. Table: stocks_stockdata (Stock Data)', 'Stores historical stock market data specific to users.\nNote: user, symbol, and date combination is set as unique_together.', headers, stock_data)

# PortfolioItem Table
portfolio_data = [
    ['id', 'Integer', 'Primary Key, Auto-increment', 'Unique ID for the portfolio item'],
    ['user_id', 'Integer', 'Foreign Key (User.id)', 'Links to the User who owns it'],
    ['symbol', 'Varchar(10)', 'Not Null', 'Stock ticker symbol'],
    ['quantity', 'Float', 'Not Null', 'Number of shares owned'],
    ['purchase_price', 'Float', 'Not Null', 'Average price per share when bought'],
    ['added_at', 'Datetime', 'Not Null (Auto_now_add)', 'Timestamp when added to portfolio'],
]
add_table_data(document, '3. Table: stocks_portfolioitem (Portfolio Item)', 'Stores the stocks currently held/watched by the user in their portfolio.', headers, portfolio_data)

# PredictionHistory Table
prediction_data = [
    ['id', 'Integer', 'Primary Key, Auto-increment', 'Unique ID for the prediction record'],
    ['user_id', 'Integer', 'Foreign Key (User.id)', 'Links to the User who requested it'],
    ['symbol', 'Varchar(10)', 'Not Null', 'Stock ticker symbol'],
    ['date', 'Date', 'Not Null (Auto_now_add)', 'Date when prediction was made'],
    ['predicted_trend', 'Varchar(20)', 'Not Null', 'Output trend (e.g., Up, Down, Stable)'],
    ['confidence', 'Float', 'Not Null', 'Extent of accuracy/confidence score'],
    ['recommendation', 'Varchar(20)', 'Not Null', 'Action suggestion (Buy/Sell/Hold)'],
    ['risk_level', 'Varchar(20)', 'Not Null', 'Associated risk (High/Medium/Low)'],
]
add_table_data(document, '4. Table: ml_module_predictionhistory', 'Stores the Machine Learning prediction results requested by users.', headers, prediction_data)

filepath = os.path.join(r'c:\Users\LENOVO\Desktop\stock morket', 'Database_Tables_Design.docx')
document.save(filepath)
print(f"Successfully saved to {filepath}")
