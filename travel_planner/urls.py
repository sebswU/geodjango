from django.urls import path
from . import views

app_name = 'travel_planner'

urlpatterns = [
    path('', views.kanban_view, name='kanban'),
    path('api/cards/', views.get_cards, name='get_cards'),
    path('api/cards/create/', views.create_card, name='create_card'),
    path('api/cards/update/', views.update_card_status, name='update_card_status'),
    path('api/cards/<int:card_id>/delete/', views.delete_card, name='delete_card'),
]
