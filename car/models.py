from django.db import models
from django.contrib.auth.models import User


class Brand(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    class Meta:
        ordering = ['name']
        verbose_name = "Brand"
        verbose_name_plural = "Brands"

    def __str__(self):
        return self.name


class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='cars', verbose_name="Brand")
    name = models.CharField(max_length=100, verbose_name="Car name")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Car price")
    image = models.ImageField(upload_to="images/", null=True, blank=True, verbose_name="Car picture")
    description = models.TextField(blank=True, null=True, verbose_name="Car description")

    class Meta:
        ordering = ['price']
        verbose_name = "Car"
        verbose_name_plural = "Cars"

    def __str__(self):
        return f"{self.name} ({self.brand.name})"

class Comment(models.Model):
    text = models.CharField(max_length=500, verbose_name="Text")
    cars = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name="Car")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Author")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Time")

    class Meta:
        verbose_name = "Comment"
        verbose_name_plural = "Comments"
        ordering = ['-created']

    def __str__(self):
        return self.user.username