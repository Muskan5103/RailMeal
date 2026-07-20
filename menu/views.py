from collections import defaultdict
from django.shortcuts import render, get_object_or_404

from restaurants.models import Restaurant
from .models import FoodItem


from django.contrib import messages

def restaurant_menu(request, restaurant_id):

    restaurant = get_object_or_404(
        Restaurant,
        id=restaurant_id
    )

    # Prevent access if restaurant is closed
    if not restaurant.is_open:

        messages.error(
            request,
            "🚫 This restaurant is currently closed."
        )

        return redirect("restaurants")

    food_items = (
        FoodItem.objects
        .filter(restaurant=restaurant)
        .select_related("category")
    )

    categories = defaultdict(list)

    for item in food_items:
        categories[item.category.name].append(item)

    context = {
        "restaurant": restaurant,
        "categories": dict(categories),
    }

    return render(
        request,
        "menu.html",
        context
    )



from django.shortcuts import render, get_object_or_404
from .models import Category, FoodItem

def food_by_category(request, category_id):

    category = get_object_or_404(Category, id=category_id)

    foods = FoodItem.objects.filter(category=category)

    return render(request, "category_foods.html", {
        "category": category,
        "foods": foods,
    })