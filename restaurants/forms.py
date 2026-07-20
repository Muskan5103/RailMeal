from django import forms
from menu.models import FoodItem, Category


class FoodForm(forms.ModelForm):

    class Meta:
        model = FoodItem
        fields = [
            "category",
            "name",
            "price",
            "image",
            "description",
            "available",
        ]


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = [
            "name",
        ]


from django import forms
from .models import Restaurant


from django import forms
from .models import Restaurant


class RestaurantProfileForm(forms.ModelForm):

    class Meta:
        model = Restaurant
        fields = [
            "name",
            "phone",
            "address",
            "description",
            "opening_time",
            "closing_time",
            "image",
        ]

        widgets = {

            "name": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "phone": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "address": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3
            }),

            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),

            "opening_time": forms.TimeInput(attrs={
                "class": "form-control",
                "type": "time"
            }),

            "closing_time": forms.TimeInput(attrs={
                "class": "form-control",
                "type": "time"
            }),

            "image": forms.FileInput(attrs={
                "class": "form-control"
            }),
        }


from menu.models import Coupon

class CouponForm(forms.ModelForm):

    class Meta:

        model = Coupon

        fields = [
            "code",
            "discount",
            "minimum_order",
            "expiry",
            "active"
        ]

        widgets = {

            "code": forms.TextInput(attrs={
                "class":"form-control"
            }),

            "discount": forms.NumberInput(attrs={
                "class":"form-control"
            }),

            "minimum_order": forms.NumberInput(attrs={
                "class":"form-control"
            }),

            "expiry": forms.DateInput(attrs={
                "type":"date",
                "class":"form-control"
            }),

            "active": forms.CheckboxInput(attrs={
                "class":"form-check-input"
            }),

        }