from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from django.contrib.auth.decorators import login_required
import razorpay

from cart.models import Cart
from menu.models import Coupon

from django.core.mail import send_mail
from django.conf import settings


@login_required(login_url="login")
def payment_page(request):

    checkout = request.session.get("checkout")

    if not checkout:
        return redirect("checkout")

    cart = Cart.objects.get(user=request.user)
    cart_items = cart.items.all()

    total = sum(item.food.price * item.quantity for item in cart_items)
    

    subtotal = total
    discount = 0
    coupon = None

    coupon_code = checkout.get("coupon_code")

    if coupon_code:

        try:

            coupon = Coupon.objects.get(
                code=coupon_code,
                active=True
            )

            if coupon.expiry >= timezone.now().date():

                if subtotal >= coupon.minimum_order:

                    discount = subtotal * coupon.discount / 100
                    total = subtotal - discount

        except Coupon.DoesNotExist:
            pass

    # Create Razorpay order every time
    client = razorpay.Client(
        auth=(
            settings.RAZORPAY_KEY_ID,
            settings.RAZORPAY_KEY_SECRET
        )
    )

    razorpay_order = client.order.create({
        "amount": int(total * 100),
        "currency": "INR",
        "payment_capture": 1
    })

    if request.method == "POST":

        payment_method = request.POST.get("payment_method")

        checkout["payment_method"] = payment_method
        request.session["checkout"] = checkout

        if payment_method == "cod":
            return redirect("place_order")

    context = {
        "cart_items": cart_items,
         "subtotal": subtotal,
    "discount": discount,
    "coupon": coupon,
        "total": total,
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "razorpay_order_id": razorpay_order["id"],
        "amount": int(total * 100),
    }

    return render(request, "payment.html", context)

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from cart.models import Cart
from orders.models import Order, OrderItem
from django.utils import timezone

@login_required(login_url='login')
def place_order(request):

    if "checkout" not in request.session:
        return redirect("checkout")

    checkout = request.session["checkout"]

    cart = Cart.objects.get(user=request.user)
    cart_items = cart.items.all()
    restaurant = cart_items.first().food.restaurant
    

    coupons = Coupon.objects.filter(
        restaurant=restaurant,
        active=True,
        expiry__gte=timezone.now().date()
    )

    subtotal = sum(
    item.food.price * item.quantity
    for item in cart_items
)

    total = subtotal

    coupon = None
    discount = 0

    coupon_code = checkout.get("coupon_code")

    if coupon_code:

        try:

            coupon = Coupon.objects.get(
                code=coupon_code,
                restaurant=restaurant,
                active=True
            )

            if (
                coupon.expiry >= timezone.now().date()
                and subtotal >= coupon.minimum_order
            ):

                discount = subtotal * coupon.discount / 100
                total = subtotal - discount

        except Coupon.DoesNotExist:
            pass
            

    if request.method == "POST":

        # Create Order
        order = Order.objects.create(
            user=request.user,
            restaurant=restaurant,
            name=checkout["name"],
            phone=checkout["phone"],
            train_number=checkout["train_number"],
            coach=checkout["coach"],
            seat=checkout["seat"],
            station=checkout["station"],
            instructions=checkout["instructions"],
            payment_method=checkout["payment_method"].upper(),
            payment_status="Pending",
            coupon=coupon,

            discount_amount=discount,

            total_amount=total,
        )

        # Create Order Items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                food=item.food,
                quantity=item.quantity,
                price=item.food.price,
            )
        # Send Order Confirmation Email
        send_mail(
            subject="🎉 RailMeal Order Confirmation",
            message=f"""
        Hello {order.name},

        Thank you for ordering with RailMeal.

        Your order has been placed successfully.

        Order Details
        -------------------------
        Order ID: #{order.id}
        Restaurant: {order.restaurant.name}
        Train Number: {order.train_number}
        Coach: {order.coach}
        Seat: {order.seat}
        Station: {order.station}

        Payment Method: {order.payment_method}
        Subtotal: ₹{subtotal}
Discount: ₹{order.discount_amount}
Final Amount: ₹{order.total_amount}

        Current Status:
        Pending

        We will notify you again when a delivery partner accepts your order and sends your delivery OTP.

        Thank you for choosing RailMeal!

        Regards,
        RailMeal Team
        """,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[order.user.email],
            fail_silently=False,
        )

        # Save order id for success page
        request.session["last_order_id"] = order.id

        # Clear cart
        cart.items.all().delete()

        # Remove checkout data
        del request.session["checkout"]

        # Redirect
        return redirect("order_success")
        
    return render(request, "place_order.html", {
    "checkout": checkout,
    "cart_items": cart_items,
    "subtotal": subtotal,
    "discount": discount,
    "coupon": coupon,
    "total": total,
})