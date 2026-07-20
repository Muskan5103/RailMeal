from django.urls import path
from . import views

urlpatterns = [

    path(
        "dashboard/",
        views.delivery_dashboard,
        name="delivery_dashboard"
    ),

    path(
        "accept/<int:order_id>/",
        views.accept_delivery,
        name="accept_delivery"
    ),

    path(
        "pickup/<int:order_id>/",
        views.pickup_order,
        name="pickup_order"
    ),

    path(
        "deliver/<int:order_id>/",
        views.deliver_order,
        name="deliver_order"
    ),
    path(
    "order/<int:order_id>/",
    views.delivery_order_detail,
    name="delivery_order_detail"
),


path(
    "history/",
    views.delivery_history,
    name="delivery_history"
),


path(
    "available-orders/",
    views.available_orders,
    name="available_orders"
),

path(
    "active-orders/",
    views.active_orders,
    name="active_orders"
),

path(
    "picked-orders/",
    views.picked_orders,
    name="picked_orders"
),

path(
    "out-for-delivery/",
    views.out_for_delivery,
    name="out_for_delivery"
),


path(
    "earnings/",
    views.delivery_earnings,
    name="delivery_earnings"
),
path(
    "deliver/<int:order_id>/",
    views.deliver_order,
    name="deliver_order",
),
]