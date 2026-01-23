# core/urls.py
from django.urls import path
from .views import home, about, MyOrdersView

app_name = "core"

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("mis-compras/", MyOrdersView.as_view(), name="my_orders"),
]

