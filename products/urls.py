# products/urls.py
from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    buy_product,
    remove_from_cart,
    cart_view,
    checkout,
)

app_name = "products"

urlpatterns = [
    path("", ProductListView.as_view(), name="products:product_list"),
    path("<int:pk>/", ProductDetailView.as_view(), name="product_detail"),
    path("buy/<int:pk>/", buy_product, name="buy_product"),

    path("carrito/", cart_view, name="cart"),
    path("carrito/eliminar/<int:item_id>/", remove_from_cart, name="remove_from_cart"),

    path("checkout/<int:order_id>/", checkout, name="checkout"),
]
