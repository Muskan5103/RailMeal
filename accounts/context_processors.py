from restaurants.models import RestaurantStaff
from delivery_partner.models import DeliveryPartner


def user_roles(request):

    is_restaurant = False
    is_delivery = False

    if request.user.is_authenticated:

        is_restaurant = RestaurantStaff.objects.filter(
            user=request.user
        ).exists()

        is_delivery = DeliveryPartner.objects.filter(
            user=request.user
        ).exists()

    return {

        "is_restaurant": is_restaurant,
        "is_delivery": is_delivery,

    }