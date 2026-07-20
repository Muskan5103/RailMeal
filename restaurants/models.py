from django.db import models
from trains.models import Station
from django.contrib.auth.models import User

class Restaurant(models.Model):

    name = models.CharField(max_length=200)

    station = models.ForeignKey(
        Station,
        on_delete=models.CASCADE
    )

    phone = models.CharField(max_length=15)

    image = models.ImageField(
        upload_to="restaurants/"
    )

    # New Fields

    address = models.TextField(blank=True)

    description = models.TextField(blank=True)

    opening_time = models.TimeField(
        null=True,
        blank=True
    )

    closing_time = models.TimeField(
        null=True,
        blank=True
    )
    is_open = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    

class RestaurantStaff(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.user.username} - {self.restaurant.name}"
    


