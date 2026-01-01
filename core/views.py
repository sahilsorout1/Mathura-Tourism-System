from django.shortcuts import render
from .models import Place, Hotel, CarService  # <--- Make sure all 3 are imported

def home(request):
    places = Place.objects.all()
    return render(request, 'home.html', {'places': places})

def services(request):
    hotels = Hotel.objects.all()
    cars = CarService.objects.all()
    return render(request, 'services.html', {'hotels': hotels, 'cars': cars})

def virtual_tour(request, place_id):
    place = Place.objects.get(id=place_id)
    return render(request, 'tour.html', {'place': place})
