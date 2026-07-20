from django.db import models
from django.contrib.auth.models import User


class DeliveryPartner(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    station = models.CharField(max_length=100)

    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name