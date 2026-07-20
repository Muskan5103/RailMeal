from django.db import models
from django.contrib.auth.models import User
from menu.models import FoodItem
from restaurants.models import Restaurant
from delivery_partner.models import DeliveryPartner
import random
from menu.models import Coupon

class Order(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="orders"
    )
    restaurant = models.ForeignKey(
    Restaurant,
    on_delete=models.CASCADE,
    related_name="orders"
)
    delivery_partner = models.ForeignKey(
    DeliveryPartner,
    on_delete=models.SET_NULL,
    null=True,
    blank=True
)
    PAYMENT_CHOICES = (
        ("ONLINE", "Online"),
        ("COD", "Cash On Delivery"),
    )

    STATUS_CHOICES = (

    ("Pending","Pending"),
    ("Accepted","Accepted"),
    ("Preparing","Preparing"),
    ("Ready","Ready"),

    ("Picked Up","Picked Up"),

    ("Out For Delivery","Out For Delivery"),

    ("Delivered","Delivered"),

    ("Cancelled","Cancelled"),

)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    name = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    train_number = models.CharField(max_length=20)

    coach = models.CharField(max_length=20)

    seat = models.CharField(max_length=20)

    station = models.CharField(max_length=100)

    instructions = models.TextField(
        blank=True,
        null=True
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES
    )

    payment_status = models.CharField(
        max_length=20,
        default="Pending"
    )
    delivery_otp = models.CharField(
    max_length=6,
    blank=True,
    null=True
)
    
    coupon = models.ForeignKey(
    Coupon,
    on_delete=models.SET_NULL,
    null=True,
    blank=True
)

    discount_amount = models.DecimalField(
    max_digits=10,
    decimal_places=2,
    default=0
)

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    def generate_otp(self):
        self.delivery_otp = str(random.randint(100000, 999999))

    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"
    



class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )

    food = models.ForeignKey(
        FoodItem,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    

    def total_price(self):
        return self.price * self.quantity

    def __str__(self):
        return self.food.name
    



from django.db import models
from django.contrib.auth.models import User


class OrderRating(models.Model):

    order = models.OneToOneField(
        "Order",
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    rating = models.IntegerField()

    review = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Order {self.order.id} - {self.rating}⭐"