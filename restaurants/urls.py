from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.restaurants,
        name="restaurants",
    ),

    path(
        "station/<int:station_id>/",
        views.station_restaurants,
        name="station_restaurants",
    ),

    path(
        "dashboard/",
        views.restaurant_dashboard,
        name="restaurant_dashboard"
    ),

    path(
        "accept/<int:order_id>/",
        views.accept_order,
        name="accept_order"
    ),

    path(
        "ready/<int:order_id>/",
        views.ready_order,
        name="ready_order"
    ),

    path(
        "order/<int:order_id>/",
        views.restaurant_order_detail,
        name="restaurant_order_detail"
    ),

    path(
        "preparing/<int:order_id>/",
        views.preparing_order,
        name="preparing_order",
    ),

    path(
        "history/",
        views.restaurant_history,
        name="restaurant_history",
    ),

    path(
        "assign-delivery/<int:order_id>/",
        views.assign_delivery_partner,
        name="assign_delivery_partner",
    ),

    # ===========================
    # MENU MANAGEMENT
    # ===========================

    path(
        "menu/",
        views.restaurant_menu,
        name="restaurant_menu_dashboard",
    ),

    path(
        "menu/add/",
        views.add_food,
        name="add_food",
    ),

    path(
        "menu/edit/<int:food_id>/",
        views.edit_food,
        name="edit_food",
    ),

    path(
        "menu/delete/<int:food_id>/",
        views.delete_food,
        name="delete_food",
    ),

    # ===========================
    # CATEGORY MANAGEMENT
    # ===========================

    path(
        "categories/",
        views.restaurant_categories,
        name="restaurant_categories",
    ),

    path(
        "categories/add/",
        views.add_category,
        name="add_category",
    ),

    path(
        "categories/edit/<int:category_id>/",
        views.edit_category,
        name="edit_category",
    ),

    path(
        "categories/delete/<int:category_id>/",
        views.delete_category,
        name="delete_category",
    ),
    path(
    "profile/",
    views.edit_restaurant_profile,
    name="restaurant_profile",
),
path(
    "profile/",
    views.restaurant_profile,
    name="restaurant_profile",
),
path(
    "food/<int:food_id>/toggle/",
    views.toggle_food,
    name="toggle_food",
),
path(
    "coupons/",
    views.restaurant_coupons,
    name="restaurant_coupons"
),

path(
    "coupons/add/",
    views.add_coupon,
    name="add_coupon"
),

path(
    "coupons/edit/<int:id>/",
    views.edit_coupon,
    name="edit_coupon"
),

path(
    "coupons/delete/<int:id>/",
    views.delete_coupon,
    name="delete_coupon"
),
path(
    "toggle-status/",
    views.toggle_restaurant_status,
    name="toggle_restaurant_status",
),
]