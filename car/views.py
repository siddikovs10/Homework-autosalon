from django.shortcuts import render, get_object_or_404
from .models import Brand, Car

def all_brands_cars(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    return render(request, 'car/all_brands_cars.html', {'brands': brands, 'cars': cars})

def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, 'car/car_detail.html', {'car': car})

def cars_by_brand(request, brand_id):
    brand = get_object_or_404(Brand, id=brand_id)
    cars = Car.objects.filter(brand=brand)
    return render(request, 'car/cars_by_brand.html', {'brand': brand, 'cars': cars})
