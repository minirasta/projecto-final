from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from .models import Order, OrderItem
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, "core/home.html")

def about(request):
    return render(request, "core/about.html")

class MyOrdersView(LoginRequiredMixin, ListView):
    model = Order
    template_name = "core/my_orders.html"
    context_object_name = "orders"

    def get_queryset(self):
        return (
            Order.objects
            .filter(user=self.request.user)
            .exclude(status=Order.CART)
            .order_by("-created")
        )


    
