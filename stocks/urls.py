from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('fetch/', views.fetch_stock_data, name='fetch_stock_data'),
    path('upload/', views.upload_csv, name='upload_csv'),
    path('portfolio/add/', views.add_to_portfolio, name='add_to_portfolio'),
    path('portfolio/remove/<int:item_id>/', views.remove_from_portfolio, name='remove_from_portfolio'),
]
