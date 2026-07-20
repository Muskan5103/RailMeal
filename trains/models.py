from django.db import models
from django.db import models


class Station(models.Model):
    station_name = models.CharField(max_length=100)
    station_code = models.CharField(max_length=10, unique=True)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.station_name


class Train(models.Model):
    train_number = models.CharField(max_length=10, unique=True)
    train_name = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.train_number} - {self.train_name}"


class TrainRoute(models.Model):

    train = models.ForeignKey(
        Train,
        on_delete=models.CASCADE
    )

    station = models.ForeignKey(
        Station,
        on_delete=models.CASCADE
    )

    arrival_time = models.TimeField()

    departure_time = models.TimeField()

    stop_number = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.train.train_name} - {self.station.station_name}"