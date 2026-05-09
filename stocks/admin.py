from django.contrib import admin
from .models import StockData

@admin.register(StockData)
class StockDataAdmin(admin.ModelAdmin):
    list_display = ('symbol', 'date', 'close_price', 'user')
    list_filter = ('symbol', 'user', 'date')
    search_fields = ('symbol',)
