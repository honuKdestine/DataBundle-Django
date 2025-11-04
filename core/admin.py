from django.contrib import admin
from .models import Offer


# Register your models here.
@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ("network", "name", "price", "validity", "created_at")
    list_filter = ("network",)
    search_fields = ("name",)
