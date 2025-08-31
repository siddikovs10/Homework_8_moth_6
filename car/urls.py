from django.urls import path
from .views import all_brands_cars, car_detail, cars_by_brand, save_comment

urlpatterns = [
    path('', all_brands_cars, name='home'),
    path('car/<int:car_id>/', car_detail, name='car_detail'),
    path('brand/<int:brand_id>/', cars_by_brand, name='cars_by_brand'),
    path('comment/save/<int:car_id>/', save_comment, name="save_comment")
]
