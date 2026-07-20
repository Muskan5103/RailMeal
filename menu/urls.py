from django.urls import path
from . import views

urlpatterns = [

    path(
        "restaurant/<int:restaurant_id>/",
        views.restaurant_menu,
        name="restaurant_menu"
    ),
    path(
    "category/<int:category_id>/",
    views.food_by_category,
    name="food_by_category",
),

]