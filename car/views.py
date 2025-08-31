from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpRequest
from .models import Brand, Car, Comment
from .forms import CommentForm

def all_brands_cars(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    return render(request, 'car/all_brands_cars.html', {'brands': brands, 'cars': cars})

def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, 'car/car_detail.html', {'car': car,"form": CommentForm()})

def cars_by_brand(request, brand_id):
    brand = get_object_or_404(Brand, id=brand_id)
    cars = Car.objects.filter(brand=brand)
    return render(request, 'car/cars_by_brand.html', {'brand': brand, 'cars': cars})

def save_comment(request: HttpRequest, car_id: int):
    if request.method == "POST":
        form = CommentForm(data=request.POST)
        if form.is_valid():
            Comment.objects.create(
                text=form.cleaned_data["text"],
                cars_id=car_id,
                user=request.user
            )
    return redirect("car_detail", car_id=car_id)
