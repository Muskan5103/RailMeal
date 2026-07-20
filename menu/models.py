from django.db import models
from restaurants.models import Restaurant


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class FoodItem(models.Model):

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=150)

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    image = models.ImageField(upload_to="foods/")

    description = models.TextField()

    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    


from django.db import models
from restaurants.models import Restaurant


class Coupon(models.Model):

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE
    )

    code = models.CharField(
        max_length=30,
        unique=True
    )

    discount = models.PositiveIntegerField(
        help_text="Discount Percentage"
    )

    minimum_order = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    expiry = models.DateField()

    active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code