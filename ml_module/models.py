from django.db import models
from django.contrib.auth.models import User

class PredictionHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    symbol = models.CharField(max_length=10)
    date = models.DateField(auto_now_add=True)
    predicted_trend = models.CharField(max_length=20)
    confidence = models.FloatField()
    recommendation = models.CharField(max_length=20)
    risk_level = models.CharField(max_length=20)
    
    class Meta:
        ordering = ['-date']
        verbose_name_plural = "Prediction History"

    def __str__(self):
        return f"{self.symbol} - {self.date} - {self.predicted_trend}"
