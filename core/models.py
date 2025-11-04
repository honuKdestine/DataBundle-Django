from django.db import models


# Create your models here.
class Offer(models.Model):
    NETWORK_CHOICES = [
        ("MTN", "MTN"),
        ("Telecel", "Telecel"),
        ("AirtelTigo", "AirtelTigo"),
    ]

    network = models.CharField(max_length=20, choices=NETWORK_CHOICES)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    validity = models.CharField(max_length=50, blank=True)  # e.g. "24 hours", "7 days"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.network} - {self.name} (GHS {self.price})"
