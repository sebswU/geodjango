from django.db import models
from django.contrib.auth.models import User
from world.models import WorldBorder

class TravelCard(models.Model):
    STATUS_CHOICES = [
        ('considering', 'Considering'),
        ('want_to_travel', 'Want to Travel'),
        ('budget_friendly', 'Budget Friendly'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='travel_cards', null=True, blank=True)
    country = models.ForeignKey(WorldBorder, on_delete=models.CASCADE, related_name='travel_cards')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='considering')
    notes = models.TextField(blank=True, null=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        unique_together = ['user', 'country']
    
    def __str__(self):
        return f"{self.country.name} - {self.get_status_display()}"
