from django.contrib import admin
from .models import TravelCard

@admin.register(TravelCard)
class TravelCardAdmin(admin.ModelAdmin):
    list_display = ['country', 'user', 'status', 'order', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['country__name', 'notes']
    ordering = ['order', '-created_at']
