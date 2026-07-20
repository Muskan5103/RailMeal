from django.urls import path
from . import views

urlpatterns = [
    path("search/", views.search_train, name="search_train"),
    path("result/", views.train_result, name="train_result"),
]