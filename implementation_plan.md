# Implementation Plan - "All Stock Market" Selection

Add a centralized way to browse and select from popular global stock markets (US, Indian, Crypto) in the dashboard and prediction pages.

## Proposed Changes

### 1. `ml_module/model_utils.py`
- Define categorized lists of popular symbols (`US_STOCKS`, `INDIAN_STOCKS`, `CRYPTOS`).

### 2. `stocks/views.py`
- Update `dashboard` view to pass these popular symbol lists to the template.

### 3. `templates/stocks/dashboard.html`
- Update the "Fetch Market Data" form to include a "Quick Select" dropdown.
- This will automatically fill the symbol field when a market is selected.

### 4. `ml_module/views.py`
- Update `predict_trend` to pass categorized symbols to the prediction page.

### 5. `templates/ml_module/prediction.html`
- Update the symbol selector to group options by "Your Data" and "Global Markets".

## Verification
- Verify that both the Dashboard and Prediction pages show the new categorized options.
- Ensure selecting an option correctly triggers data fetching or analysis.
