from django.contrib import admin
from .models import Order, OrderItem

admin.site.register(Order)
admin.site.register(OrderItem)

from .models import OrderRating

@admin.register(OrderRating)
class OrderRatingAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "user",
        "rating",
        "created_at",
    )