from django.contrib import admin
from .models import Restaurant

admin.site.register(Restaurant)

from django.contrib import admin
from .models import Restaurant, RestaurantStaff


admin.site.register(RestaurantStaff)