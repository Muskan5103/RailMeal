from django.shortcuts import render
from .models import Train, TrainRoute


def search_train(request):
    return render(request, "search_train.html")


def train_result(request):

    query = request.GET.get("query")

    train = Train.objects.filter(
        train_number=query
    ).first()

    if not train:

        train = Train.objects.filter(
            train_name__icontains=query
        ).first()

    routes = []

    if train:

        routes = TrainRoute.objects.filter(
            train=train
        ).order_by("stop_number")

    return render(
        request,
        "train_result.html",
        {
            "train": train,
            "routes": routes
        }
    )