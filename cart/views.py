from django.http import JsonResponse
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Cart, CartItem
from menu.models import FoodItem


from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from menu.models import FoodItem
from .models import Cart, CartItem


@login_required(login_url='login')
def add_to_cart(request, food_id):

    food = get_object_or_404(FoodItem, id=food_id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    
    first_item = cart.items.select_related("food__restaurant").first()

    if first_item:
        current_restaurant = first_item.food.restaurant

        if current_restaurant != food.restaurant:
            return JsonResponse({
                "success": False,
                "different_restaurant": True,
                "message": "Your cart contains items from another restaurant."
            })

    
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        food=food
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return JsonResponse({
        "success": True,
        "cart_count": cart.items.count()
    })

from django.shortcuts import render

@login_required(login_url='login')
def cart_page(request):

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_items = cart.items.all()

    total = 0

    for item in cart_items:
        total += item.food.price * item.quantity

    context = {
        "cart": cart,
        "cart_items": cart_items,
        "total": total,
    }

    return render(request, "cart.html", context)


from django.shortcuts import redirect, get_object_or_404
from .models import CartItem


@login_required(login_url='login')
def increase_quantity(request, item_id):

    item = get_object_or_404(CartItem, id=item_id)

    item.quantity += 1
    item.save()

    return redirect("cart")


@login_required(login_url='login')
def decrease_quantity(request, item_id):

    item = get_object_or_404(CartItem, id=item_id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect("cart")


@login_required(login_url='login')
def remove_item(request, item_id):

    item = get_object_or_404(CartItem, id=item_id)

    item.delete()

    return redirect("cart")


from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Cart

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Cart

from menu.models import Coupon
from django.utils import timezone


@login_required(login_url="login")
def checkout(request):

    cart = Cart.objects.get(user=request.user)
    cart_items = cart.items.all()

    if not cart_items.exists():
        return redirect("cart")

    total = sum(
        item.food.price * item.quantity
        for item in cart_items
    )

    # Get restaurant from first cart item
    restaurant = cart_items.first().food.restaurant

    # Active coupons for this restaurant
    coupons = Coupon.objects.filter(
        restaurant=restaurant,
        active=True,
        expiry__gte=timezone.now().date()
    )

    if request.method == "POST":

        request.session["checkout"] = {
            "name": request.POST.get("name"),
            "phone": request.POST.get("phone"),
            "train_number": request.session.get("train_number", ""),
            "station": request.session.get("station", ""),
            "coach": request.POST.get("coach"),
            "seat": request.POST.get("seat"),
            "instructions": request.POST.get("instructions"),

            # NEW
            "coupon_code": request.POST.get("coupon_code", "")
        }

        return redirect("payment")

    return render(
        request,
        "checkout.html",
        {
            "cart_items": cart_items,
            "total": total,
            "coupons": coupons,
        }
    )


@login_required(login_url='login')
def replace_cart(request, food_id):

    food = get_object_or_404(FoodItem, id=food_id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    # Remove old items
    cart.items.all().delete()

    # Add new item
    CartItem.objects.create(
        cart=cart,
        food=food,
        quantity=1
    )

    return JsonResponse({
        "success": True,
        "cart_count": cart.items.count()
    })