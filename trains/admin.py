from django.contrib import admin
from .models import Station, Train, TrainRoute


admin.site.register(Station)
admin.site.register(Train)
admin.site.register(TrainRoute)