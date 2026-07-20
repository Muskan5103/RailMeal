from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from delivery_partner.models import DeliveryPartner
from restaurants.models import RestaurantStaff

def register(request):

    if request.method == "POST":

        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirm = request.POST["confirm"]

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration Successful.")
        return redirect("login")

    return render(request, "register.html")


from django.contrib.auth import authenticate, login
from django.shortcuts import redirect
from restaurants.models import RestaurantStaff
from delivery_partner.models import DeliveryPartner

def user_login(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:

            login(request, user)

            next_url = request.GET.get("next")
            if next_url:
                return redirect(next_url)

            # Super Admin
            # Super Admin
            if user.is_superuser:
                return redirect("/admin-dashboard/")

            # Restaurant Staff
            if RestaurantStaff.objects.filter(user=user).exists():
                return redirect("restaurant_dashboard")

            # Delivery Partner
            if DeliveryPartner.objects.filter(user=user).exists():
                return redirect("delivery_dashboard")

            # Customer
            return redirect("home")

    return render(request, "login.html")


def user_logout(request):
    logout(request)
    return redirect("home")