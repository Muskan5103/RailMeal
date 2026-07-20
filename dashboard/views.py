from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum, Avg
from django.utils import timezone
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from orders.models import Order, OrderRating
from restaurants.models import Restaurant
from delivery_partner.models import DeliveryPartner
from menu.models import FoodItem
from trains.models import Station
from django.db.models import Count, Sum
from orders.models import OrderItem
from django.db.models.functions import TruncDate
from django.db.models import Count
from django.db.models import Q
from datetime import timedelta

@staff_member_required
def admin_dashboard(request):

    today = timezone.now().date()

    selected_filter = request.GET.get("filter", "all")

    orders = Order.objects.all()

    if selected_filter == "today":
        orders = orders.filter(created_at__date=today)

    elif selected_filter == "week":
        orders = orders.filter(
            created_at__date__gte=today - timedelta(days=6)
        )

    elif selected_filter == "month":
        orders = orders.filter(
            created_at__month=today.month,
            created_at__year=today.year
        )

    elif selected_filter == "year":
        orders = orders.filter(
            created_at__year=today.year
        )
    last7 = today - timedelta(days=6)

    daily_data = (
    orders.filter(status="Delivered")

        .annotate(day=TruncDate("created_at"))
        .values("day")
        .annotate(total=Sum("total_amount"))
        .order_by("day")
    )

    revenue_labels = [x["day"].strftime("%d %b") for x in daily_data]
    revenue_values = [float(x["total"]) for x in daily_data]
    status_labels = [
    "Pending",
    "Accepted",
    "Preparing",
    "Ready",
    "Picked Up",
    "Out For Delivery",
    "Delivered",
    "Cancelled",
]

    status_values = [
    orders.filter(status="Pending").count(),
    orders.filter(status="Accepted").count(),
    orders.filter(status="Preparing").count(),
    orders.filter(status="Ready").count(),
    orders.filter(status="Picked Up").count(),
    orders.filter(status="Out For Delivery").count(),
    orders.filter(status="Delivered").count(),
    orders.filter(status="Cancelled").count(),
]
    top_restaurants = (
    Restaurant.objects.annotate(
        revenue=Sum(
            "orders__total_amount",
            filter=Q(orders__in=orders)
        ),
        total_orders=Count(
            "orders",
            filter=Q(orders__in=orders)
        )
    )
    .order_by("-revenue")[:5]
)
    top_foods = (
    FoodItem.objects
    .annotate(
        sold=Sum("orderitem__quantity")
    )
    .order_by("-sold")[:10]
)
    recent_orders = (
    orders
    .select_related(
        "restaurant",
        "user"
    )
    .order_by("-created_at")[:10]
)
    latest_reviews = (
    OrderRating.objects
    .select_related(
        "user",
        "order"
    )
    .order_by("-created_at")[:5]
)

    context = {

        "total_orders": orders.count(),

        "total_customers":
            User.objects.filter(
                is_staff=False,
                is_superuser=False
            ).count(),

        "total_restaurants":
            Restaurant.objects.count(),

        "total_delivery":
            DeliveryPartner.objects.count(),

        "total_food":
            FoodItem.objects.count(),

        "total_station":
            Station.objects.count(),

        "today_orders": orders.filter(
    created_at__date=today
).count(),

        "pending":
            orders.filter(
                status="Pending"
            ).count(),

        "accepted":
            orders.filter(
                status="Accepted"
            ).count(),

        "preparing":
            orders.filter(
                status="Preparing"
            ).count(),

        "ready":
            orders.filter(
                status="Ready"
            ).count(),

        "picked":
            orders.filter(
                status="Picked Up"
            ).count(),

        "out":
            orders.filter(
                status="Out For Delivery"
            ).count(),

        "delivered":
            orders.filter(
                status="Delivered"
            ).count(),

        "cancelled":
            orders.filter(
                status="Cancelled"
            ).count(),

        "today_revenue":
            orders.filter(
                status="Delivered",
                created_at__date=today
            ).aggregate(
                total=Sum("total_amount")
            )["total"] or 0,

        "total_revenue":
            orders.filter(
                status="Delivered"
            ).aggregate(
                total=Sum("total_amount")
            )["total"] or 0,

        "average_rating":
            round(
                OrderRating.objects.aggregate(
                    avg=Avg("rating")
                )["avg"] or 0,
                1
            ),
            "revenue_labels": revenue_labels,
    "revenue_values": revenue_values,
    "status_labels": status_labels,
    "status_values": status_values,
    "top_restaurants": top_restaurants,

    "top_foods": top_foods,

    "recent_orders": recent_orders,

    "latest_reviews": latest_reviews,
    "selected_filter": selected_filter,
    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )