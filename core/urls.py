from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('tour/<int:place_id>/', views.virtual_tour, name='tour'), 
]
