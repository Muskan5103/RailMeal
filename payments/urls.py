from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.payment_page,
        name="payment"
    ),
    path("place-order/", views.place_order, name="place_order"),

]