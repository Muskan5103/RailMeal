from django.shortcuts import render, get_object_or_404

from .models import Restaurant
from trains.models import Station
from django.db.models.functions import TruncDate
from django.db.models import Count
from datetime import timedelta

def station_restaurants(request, station_id):

    station = get_object_or_404(
        Station,
        id=station_id
    )

    restaurants = Restaurant.objects.filter(
        station=station
    )

    # Save selected station
    request.session["station"] = station.station_name

    # Save train number from URL
    train_number = request.GET.get("train")

    if train_number:
        request.session["train_number"] = train_number

    return render(
        request,
        "restaurants.html",
        {
            "station": station,
            "restaurants": restaurants,
        },
    )



def restaurants(request):
    restaurants = Restaurant.objects.all()

    return render(request, "restaurants.html", {
        "restaurants": restaurants
    })


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import RestaurantStaff

from django.db.models import Sum
from orders.models import Order
from django.db.models import Sum
from django.utils import timezone


@login_required(login_url="login")
def restaurant_dashboard(request):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    orders = Order.objects.filter(
        restaurant=staff.restaurant
    ).order_by("-created_at")

    total_orders = orders.count()

    pending_orders = orders.filter(status="Pending").count()

    preparing_orders = orders.filter(status="Preparing").count()

    ready_orders = orders.filter(status="Ready").count()

    delivered_today = orders.filter(
        status="Delivered",
        created_at__date=timezone.now().date()
    ).count()

    partners = DeliveryPartner.objects.filter(
    is_available=True
).order_by("station", "name")

    today_earnings = (
        orders.filter(
            status="Delivered",
            created_at__date=timezone.now().date()
        ).aggregate(total=Sum("total_amount"))["total"]
        or 0
    )

    month_earnings = (
        orders.filter(
            status="Delivered",
            created_at__year=timezone.now().year,
            created_at__month=timezone.now().month
        ).aggregate(total=Sum("total_amount"))["total"]
        or 0
    )
    # Daily Sales (Last 7 Days)
    daily_sales = (
        orders.filter(status="Delivered")
        .annotate(day=TruncDate("created_at"))
        .values("day")
        .annotate(total=Sum("total_amount"))
        .order_by("day")
    )

    sales_labels = [
        item["day"].strftime("%d %b")
        for item in daily_sales
    ]

    sales_data = [
        float(item["total"] or 0)
        for item in daily_sales
    ]


    # Weekly Orders (Last 7 Days)

    last_week = timezone.now() - timedelta(days=7)

    weekly_orders = (
        orders.filter(created_at__gte=last_week)
        .annotate(day=TruncDate("created_at"))
        .values("day")
        .annotate(count=Count("id"))
        .order_by("day")
    )

    weekly_labels = [
        item["day"].strftime("%a")
        for item in weekly_orders
    ]

    weekly_data = [
        item["count"]
        for item in weekly_orders
    ]


    # Order Status Pie Chart

    status_labels = [
        "Pending",
        "Accepted",
        "Preparing",
        "Ready",
        "Delivered"
    ]

    status_data = [

        orders.filter(status="Pending").count(),

        orders.filter(status="Accepted").count(),

        orders.filter(status="Preparing").count(),

        orders.filter(status="Ready").count(),

        orders.filter(status="Delivered").count(),

    ]

    context = {
        "staff": staff,
        "orders": orders,
        "partners": partners,
        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "preparing_orders": preparing_orders,
        "ready_orders": ready_orders,
        "delivered_today": delivered_today,

        "today_earnings": today_earnings,
        "month_earnings": month_earnings,
        "sales_labels": sales_labels,
"sales_data": sales_data,

"weekly_labels": weekly_labels,
"weekly_data": weekly_data,

"status_labels": status_labels,
"status_data": status_data,
    }

    return render(
        request,
        "restaurants/dashboard.html",
        context
    )

from django.shortcuts import get_object_or_404, redirect


def accept_order(request, order_id):

    # Get logged-in restaurant staff first
    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    # Then get the order for this restaurant only
    order = get_object_or_404(
        Order,
        id=order_id,
        restaurant=staff.restaurant
    )

    order.status = "Accepted"
    order.save()

    return redirect("restaurant_dashboard")


def ready_order(request, order_id):

    # Get logged-in restaurant staff first
    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    # Then get the order for this restaurant only
    order = get_object_or_404(
        Order,
        id=order_id,
        restaurant=staff.restaurant
    )

    order.status = "Ready"
    order.save()

    return redirect("restaurant_dashboard")


from django.shortcuts import render, get_object_or_404
from orders.models import Order
from .models import RestaurantStaff

def restaurant_order_detail(request, order_id):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    order = get_object_or_404(
    Order,
    id=order_id,
    restaurant=staff.restaurant
)

    order_items = order.items.all()

    context = {
        "staff": staff,
        "order": order,
        "order_items": order_items,
    }

    return render(
        request,
        "restaurants/order_detail.html",
        context
    )



def preparing_order(request, order_id):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    order = get_object_or_404(
        Order,
        id=order_id,
        restaurant=staff.restaurant
    )

    order.status = "Preparing"
    order.save()

    return redirect("restaurant_dashboard")



@login_required(login_url="login")
def restaurant_history(request):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    orders = Order.objects.filter(
        restaurant=staff.restaurant,
        status="Delivered"
    ).order_by("-created_at")

    return render(
        request,
        "restaurants/history.html",
        {
            "orders": orders,
        }
    )



from delivery_partner.models import DeliveryPartner
from django.contrib import messages

@login_required(login_url="login")
def assign_delivery_partner(request, order_id):

    if request.method == "POST":

        order = get_object_or_404(Order, id=order_id)

        partner = get_object_or_404(
            DeliveryPartner,
            id=request.POST.get("partner_id")
        )

        order.delivery_partner = partner
        order.save()

        messages.success(
            request,
            f"Order #{order.id} assigned to {partner.name}."
        )

    return redirect("restaurant_dashboard")


from menu.models import FoodItem, Category
from .forms import FoodForm, CategoryForm


@login_required(login_url="login")
def restaurant_menu(request):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    foods = FoodItem.objects.filter(
        restaurant=staff.restaurant
    ).order_by("category", "name")

    return render(
        request,
        "restaurants/menu.html",
        {
            "foods": foods,
        },
    )




@login_required(login_url="login")
def add_food(request):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    if request.method == "POST":

        form = FoodForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            food = form.save(commit=False)

            food.restaurant = staff.restaurant

            food.save()

            messages.success(
                request,
                "Food added successfully."
            )

            return redirect("restaurant_menu_dashboard")

    else:

        form = FoodForm()

    return render(
        request,
        "restaurants/add_food.html",
        {
            "form": form,
        }
    )

@login_required(login_url="login")
def edit_food(request, food_id):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    food = get_object_or_404(
        FoodItem,
        id=food_id,
        restaurant=staff.restaurant
    )

    if request.method == "POST":

        form = FoodForm(
            request.POST,
            request.FILES,
            instance=food
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Food updated successfully."
            )

            return redirect("restaurant_menu_dashboard")

    else:

        form = FoodForm(instance=food)

    return render(
        request,
        "restaurants/add_food.html",
        {
            "form": form,
        }
    )



@login_required(login_url="login")
def delete_food(request, food_id):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    food = get_object_or_404(
        FoodItem,
        id=food_id,
        restaurant=staff.restaurant
    )

    food.delete()

    messages.success(
        request,
        "Food deleted successfully."
    )

    return redirect("restaurant_menu_dashboard")



@login_required(login_url="login")
def restaurant_categories(request):

    categories = Category.objects.all().order_by("name")

    return render(
        request,
        "restaurants/categories.html",
        {
            "categories": categories,
        }
    )


@login_required(login_url="login")
def add_category(request):

    if request.method == "POST":

        form = CategoryForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Category added successfully."
            )

            return redirect("restaurant_categories")

    else:

        form = CategoryForm()

    return render(
        request,
        "restaurants/category_form.html",
        {
            "form": form,
        }
    )


@login_required(login_url="login")
def edit_category(request, category_id):

    category = get_object_or_404(
        Category,
        id=category_id
    )

    if request.method == "POST":

        form = CategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Category updated successfully."
            )

            return redirect("restaurant_categories")

    else:

        form = CategoryForm(
            instance=category
        )

    return render(
        request,
        "restaurants/category_form.html",
        {
            "form": form,
        }
    )


@login_required(login_url="login")
def delete_category(request, category_id):

    category = get_object_or_404(
        Category,
        id=category_id
    )

    category.delete()

    messages.success(
        request,
        "Category deleted successfully."
    )

    return redirect("restaurant_categories")



from .forms import RestaurantProfileForm


@login_required(login_url="login")
def edit_restaurant_profile(request):

    staff = get_object_or_404(

        RestaurantStaff,

        user=request.user

    )

    restaurant = staff.restaurant

    if request.method == "POST":

        form = RestaurantProfileForm(

            request.POST,

            request.FILES,

            instance=restaurant

        )

        if form.is_valid():

            form.save()

            messages.success(

                request,

                "Restaurant updated successfully."

            )

            return redirect("restaurant_dashboard")

    else:

        form = RestaurantProfileForm(instance=restaurant)

    return render(

        request,

        "restaurants/edit_profile.html",

        {

            "form": form

        }

    )


from .forms import RestaurantProfileForm

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

@login_required(login_url="login")
def restaurant_profile(request):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    restaurant = staff.restaurant

    if request.method == "POST":

        form = RestaurantProfileForm(
            request.POST,
            request.FILES,
            instance=restaurant
        )

        if form.is_valid():

            form.save()

            return redirect("restaurant_dashboard")

    else:

        form = RestaurantProfileForm(
            instance=restaurant
        )

    return render(
        request,
        "restaurants/edit_profile.html",
        {
            "form": form
        }
    )


from menu.models import FoodItem

@login_required(login_url="login")
def toggle_food(request, food_id):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    food = get_object_or_404(
        FoodItem,
        id=food_id,
        restaurant=staff.restaurant
    )

    food.available = not food.available
    food.save()

    return redirect("restaurant_menu_dashboard")



from menu.models import Coupon
from .forms import CouponForm


@login_required(login_url="login")
def restaurant_coupons(request):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    coupons = Coupon.objects.filter(
        restaurant=staff.restaurant
    )

    return render(
        request,
        "restaurants/coupons.html",
        {
            "coupons":coupons
        }
    )

@login_required(login_url="login")
def add_coupon(request):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    if request.method=="POST":

        form = CouponForm(request.POST)

        if form.is_valid():

            coupon=form.save(commit=False)

            coupon.restaurant=staff.restaurant

            coupon.save()

            return redirect("restaurant_coupons")

    else:

        form=CouponForm()

    return render(
        request,
        "restaurants/add_coupon.html",
        {
            "form":form
        }
    )


@login_required(login_url="login")
def edit_coupon(request,id):

    staff=get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    coupon=get_object_or_404(
        Coupon,
        id=id,
        restaurant=staff.restaurant
    )

    if request.method=="POST":

        form=CouponForm(
            request.POST,
            instance=coupon
        )

        if form.is_valid():

            form.save()

            return redirect("restaurant_coupons")

    else:

        form=CouponForm(instance=coupon)

    return render(
        request,
        "restaurants/add_coupon.html",
        {
            "form":form
        }
    )



@login_required(login_url="login")
def delete_coupon(request,id):

    staff=get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    coupon=get_object_or_404(
        Coupon,
        id=id,
        restaurant=staff.restaurant
    )

    coupon.delete()

    return redirect("restaurant_coupons")



@login_required(login_url="login")
def toggle_restaurant_status(request):

    staff = get_object_or_404(
        RestaurantStaff,
        user=request.user
    )

    restaurant = staff.restaurant

    restaurant.is_open = not restaurant.is_open
    restaurant.save()

    return redirect("restaurant_dashboard")