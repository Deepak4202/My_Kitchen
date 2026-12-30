from django.db import models

# Create your models here.

class FoodCategory(models.Model):

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Menu(models.Model):

    name = models.CharField(max_length=100)

    category = models.ForeignKey(
        FoodCategory,
        on_delete=models.CASCADE
    )

    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="food_images/", blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name