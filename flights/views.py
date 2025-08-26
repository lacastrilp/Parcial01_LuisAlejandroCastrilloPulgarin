from django.shortcuts import render, redirect
from .forms import FlightForm
from .models import Flight
from django.db.models import Avg, Count

def index(request):
    return render(request, "flights/index.html")

def register_flight(request):
    if request.method == "POST":
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("list_flight")
    else:
        form = FlightForm()
    return render(request, "flights/register.html", {"form": form})

def list_flight(request):
    flights = Flight.objects.all().order_by("price")
    return render(request, "flights/list.html", {"flights": flights})

def statistics_flight(request):
    total_nationals = Flight.objects.filter(type="Nacional").count()
    total_internationals = Flight.objects.filter(type="Internacional").count()
    average_nationals = Flight.objects.filter(type="Nacional").aggregate(Avg("price"))["price__avg"]

    return render(request, "flights/statistics.html", {
        "total_nationals": total_nationals,
        "total_internationals": total_internationals,
        "average_nationals": average_nationals
    })
