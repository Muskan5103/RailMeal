from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("home.urls")),
    path('train/', include('trains.urls')),
    path("restaurants/", include("restaurants.urls")),
    path("menu/", include("menu.urls")),
    path("cart/", include("cart.urls")),
    path("payment/", include("payments.urls")),
    path("accounts/", include("accounts.urls")),
    path("orders/", include("orders.urls")),
    path(
    "delivery/",
    include("delivery_partner.urls")
),
path("admin-dashboard/", include("dashboard.urls")),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)