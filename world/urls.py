from django.urls import path
from . import views

urlpatterns = [
    path('', views.map_view, name='map'),
    path('query/', views.query_location, name='query_location'),
]
