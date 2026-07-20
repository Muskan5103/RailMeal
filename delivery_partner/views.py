from django.contrib import messages

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

import orders

from .models import DeliveryPartner
from orders.models import Order





@login_required(login_url="login")
def delivery_dashboard(request):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    available_orders = Order.objects.filter(
    status="Ready",
    delivery_partner=partner
)

    my_orders = Order.objects.filter(
        delivery_partner=partner
    ).order_by("-created_at")

    available_count = available_orders.count()

    picked_count = my_orders.filter(
        status="Picked Up"
    ).count()

    out_count = my_orders.filter(
        status="Out For Delivery"
    ).count()

    active_count = my_orders.exclude(
        status="Delivered"
    ).count()

    delivered_count = my_orders.filter(
        status="Delivered"
    ).count()

    # ₹40 per delivered order
    today_earnings = delivered_count * 40

    context = {
        "partner": partner,
        "available_orders": available_orders,
        "my_orders": my_orders,
        "available_count": available_count,
        "picked_count": picked_count,
        "out_count": out_count,
        "active_count": active_count,
        "delivered_count": delivered_count,
        "today_earnings": today_earnings,
    }

    return render(
        request,
        "delivery_partner/dashboard.html",
        context
    )


from django.core.mail import send_mail
from django.conf import settings

@login_required(login_url="login")
def accept_delivery(request, order_id):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    order = get_object_or_404(
        Order,
        id=order_id
    )

    if order.delivery_partner != partner:
        messages.error(
            request,
            "This order is not assigned to you."
        )
        return redirect("delivery_dashboard")
    order.status = "Picked Up"

    # Generate OTP
    order.generate_otp()

    order.save()
    print("Customer Email:", order.user.email)
    print("OTP:", order.delivery_otp)

    send_mail(
        subject="RailMeal Delivery OTP",
        message=f"""
Hello {order.name},

Your order has been accepted by our delivery partner.

Delivery Partner: {partner.user.username}

Your Delivery OTP is:

{order.delivery_otp}

Please share this OTP only after receiving your food.

Thank you,
RailMeal
""",
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[order.user.email],
        fail_silently=False,
    )

    messages.success(
        request,
        "Order accepted. OTP sent to customer."
    )

    return redirect("delivery_dashboard")


@login_required(login_url="login")
def pickup_order(request, order_id):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    order = get_object_or_404(
        Order,
        id=order_id,
        delivery_partner=partner
    )

    order.status = "Out For Delivery"
    order.save()

    return redirect("delivery_dashboard")

from django.urls import reverse
from django.contrib import messages

@login_required(login_url="login")
def deliver_order(request, order_id):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    order = get_object_or_404(
        Order,
        id=order_id,
        delivery_partner=partner
    )

    if request.method == "POST":

        entered_otp = request.POST.get("otp")

        if entered_otp == order.delivery_otp:

            order.status = "Delivered"

            order.delivery_otp = ""

            order.save()
            rating_url = request.build_absolute_uri(
    reverse("rate_order", args=[order.id])
)
            send_mail(
    subject="🎉 Order Delivered Successfully",
    message=f"""
Hello {order.name},

Your RailMeal order has been delivered successfully.

Order ID: #{order.id}

Restaurant:
{order.restaurant.name}

Amount:
₹{order.total_amount}

Thank you for choosing RailMeal.

We hope you enjoyed your meal.

⭐ Rate your order here:
    {rating_url}

Regards,
RailMeal Team
""",
    from_email=settings.EMAIL_HOST_USER,
    recipient_list=[order.user.email],
    fail_silently=False,
)

            messages.success(
                request,
                "Order delivered successfully."
            )

            return redirect("delivery_dashboard")

        else:

            messages.error(
                request,
                "Invalid OTP."
            )

    return render(
        request,
        "delivery_partner/verify_otp.html",
        {
            "order": order
        }
    )


from orders.models import Order


@login_required(login_url="login")
def delivery_order_detail(request, order_id):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    order = get_object_or_404(
        Order,
        id=order_id
    )

    order_items = order.items.all()

    return render(
        request,
        "delivery_partner/order_detail.html",
        {
            "partner": partner,
            "order": order,
            "order_items": order_items,
        }
    )

from django.db.models import Avg
from orders.models import Order, OrderRating


@login_required(login_url="login")
def delivery_history(request):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    orders = Order.objects.filter(
        delivery_partner=partner,
        status="Delivered"
    ).order_by("-created_at")

    total_deliveries = orders.count()

    total_earnings = total_deliveries * 40

    average_rating = OrderRating.objects.filter(
    order__delivery_partner=partner
).aggregate(
    Avg("rating")
)["rating__avg"] or 0
    

    

    return render(
    request,
    "delivery_partner/history.html",
    {
        "orders": orders,
        "total_deliveries": total_deliveries,
        "total_earnings": total_earnings,
        "average_rating": round(average_rating, 1),
    }
    )



@login_required(login_url="login")
def available_orders(request):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    orders = Order.objects.filter(
        status="Ready",
        station=partner.station,
        delivery_partner__isnull=True
    )

    return render(
        request,
        "delivery_partner/orders_list.html",
        {
            "orders": orders,
         "title": "Available Orders",
        }
    )


@login_required(login_url="login")
def active_orders(request):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    orders = Order.objects.filter(
        delivery_partner=partner
    ).exclude(status="Delivered")

    return render(
        request,
        "delivery_partner/orders_list.html",
        {
            "orders": orders,
            "title": "Active Orders",
        }
    )


@login_required(login_url="login")
def picked_orders(request):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    orders = Order.objects.filter(
        delivery_partner=partner,
        status="Picked Up"
    )

    return render(
        request,
        "delivery_partner/orders_list.html",
        {
            "orders": orders,
            "title": "Picked Up Orders",
            }
    )


@login_required(login_url="login")
def out_for_delivery(request):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    orders = Order.objects.filter(
        delivery_partner=partner,
        status="Out For Delivery"
    )

    return render(
        request,
        "delivery_partner/orders_list.html",
        {
            "orders": orders,
            "title": "Out For Delivery",
            }
    )


@login_required(login_url="login")
def delivery_earnings(request):

    partner = get_object_or_404(
        DeliveryPartner,
        user=request.user
    )

    orders = Order.objects.filter(
        delivery_partner=partner,
        status="Delivered"
    )

    return render(
        request,
        "delivery_partner/orders_list.html",
        {
            "orders": orders,
            "total": orders.count() * 40,
            "title": "Delivery Earnings",
        }
    )