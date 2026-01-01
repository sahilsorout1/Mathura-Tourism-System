from django.db import models

# 1. Places to Visit (e.g., Prem Mandir)
class Place(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='places/')
    virtual_tour_url = models.URLField(help_text="Link to YouTube 360 or Google Map view")

    def __str__(self):
        return self.name

# 2. Hotels in Mathura
class Hotel(models.Model):
    name = models.CharField(max_length=100)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    image = models.ImageField(upload_to='hotels/')

    def __str__(self):
        return self.name

# 3. Car Services
class CarService(models.Model):
    car_name = models.CharField(max_length=100)
    driver_name = models.CharField(max_length=100)
    rate_per_km = models.DecimalField(max_digits=6, decimal_places=2)
    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.car_name
