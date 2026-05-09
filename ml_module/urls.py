from django.urls import path
from . import views

urlpatterns = [
    path('predict/', views.predict_trend, name='predict_trend'),
    path('history/', views.prediction_history, name='prediction_history'),
    path('export/<str:symbol>/', views.export_pdf_report, name='export_pdf_report'),
    path('backtest/<str:symbol>/', views.backtest_view, name='backtest_view'),
]
