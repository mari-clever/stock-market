from django.db import models
from django.contrib.auth.models import User

class StockData(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='stocks')
    symbol = models.CharField(max_length=10)
    date = models.DateField()
    open_price = models.FloatField()
    high_price = models.FloatField()
    low_price = models.FloatField()
    close_price = models.FloatField()
    adj_close = models.FloatField()
    volume = models.BigIntegerField()

    @property
    def price_change(self):
        return self.close_price - self.open_price

    class Meta:
        unique_together = ('user', 'symbol', 'date')
        verbose_name_plural = "Stock Data"

    def __str__(self):
        return f"{self.symbol} - {self.date}"

class PortfolioItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='portfolio')
    symbol = models.CharField(max_length=10)
    quantity = models.FloatField()
    purchase_price = models.FloatField()
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.symbol}"
