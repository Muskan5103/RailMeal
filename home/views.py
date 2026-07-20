from django.shortcuts import render, redirect
from django.contrib import messages

from trains.models import Station
from restaurants.models import Restaurant, RestaurantStaff
from delivery_partner.models import DeliveryPartner
from menu.models import Category
from .models import Contact


def home(request):

    if request.user.is_authenticated:

        # Super Admin
        if request.user.is_superuser:
            return redirect("/admin/")

        # Restaurant Staff
        if RestaurantStaff.objects.filter(
            user=request.user
        ).exists():
            return redirect("restaurant_dashboard")

        # Delivery Partner
        if DeliveryPartner.objects.filter(
            user=request.user
        ).exists():
            return redirect("delivery_dashboard")

    if request.method == "POST":

        Contact.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message"),
        )

        messages.success(
            request,
            "Your message has been sent successfully!"
        )

    stations = Station.objects.all()[:6]
    restaurants = Restaurant.objects.all()[:4]
    categories = Category.objects.all()

    context = {
        "stations": stations,
        "restaurants": restaurants,
        "categories": categories,
    }

    return render(request, "home.html", context)