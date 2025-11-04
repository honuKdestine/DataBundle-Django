from django.shortcuts import render
from .models import Offer


# Create your views here.
def index(request):
    # Temporary dummy data (will load from DB later)
    # offers = [
    #     {"name": "MTN 1GB", "price": 10, "description": "Valid for 24 hours"},
    #     {"name": "AirtelTigo 5GB", "price": 40, "description": "Valid for 7 days"},
    #     {"name": "Telecel 10GB", "price": 75, "description": "Valid for 30 days"},
    #     {"name": "MTN 10GB", "price": 300, "description": "Valid for 45 days"},
    #     {"name": "AirtelTigo 10GB", "price": 270, "description": "Valid for 30 days"},
    #     {"name": "MTN 100GB", "price": 250, "description": "Valid for 30 days"},
    # ]
    offers = Offer.objects.all().order_by("-created_at")

    return render(request, "core/index.html", {"offers": offers})
