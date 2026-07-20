from django.urls import path
from . import views

urlpatterns = [
    path(
        "success/",
        views.order_success,
        name="order_success",
    ),
    path("track/", views.track_order, name="track_order"),

    path(
    "rating/<int:order_id>/",
    views.rate_order,
    name="rate_order"
),
path(
    "history/",
    views.order_history,
    name="order_history",
),

path(
    "track/",
    views.track_order,
    name="track_order",
),

path(
    "track/<int:order_id>/",
    views.track_order_detail,
    name="track_order_detail",
),
path(
    "invoice/<int:order_id>/",
    views.invoice,
    name="invoice"
),

path(
    "invoice/<int:order_id>/pdf/",
    views.invoice_pdf,
    name="invoice_pdf"
),
]
