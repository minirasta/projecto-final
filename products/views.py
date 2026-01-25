from django.views.generic import ListView, DetailView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.db import transaction

from .models import Product
from core.models import Order, OrderItem



# PRODUCTOS


class ProductListView(ListView):
    model = Product
    template_name = "products/product_list.html"
    context_object_name = "products"


class ProductDetailView(DetailView):
    model = Product
    template_name = "products/product_detail.html"
    context_object_name = "product"



# CARRITO - AGREGAR


@login_required
@transaction.atomic
def buy_product(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if product.stock <= 0:
        messages.error(request, "Producto sin stock disponible")
        return redirect("products:product_detail", pk=pk)

    # Obtener o crear carrito activo
    order, _ = Order.objects.get_or_create(
        user=request.user,
        status=Order.CART
    )

    # Crear o actualizar item
    item, created = OrderItem.objects.get_or_create(
        order=order,
        product=product,
        defaults={"price": product.price}
    )

    if not created:
        item.quantity += 1

    item.save()

    # Descontar stock
    product.stock -= 1
    product.save()

    messages.success(request, "Producto agregado al carrito")

    return redirect("products:cart")



# CARRITO - ELIMINAR


@login_required
@transaction.atomic
def remove_from_cart(request, item_id):
    item = get_object_or_404(
        OrderItem,
        id=item_id,
        order__user=request.user,
        order__status=Order.CART
    )

    # Devolver stock
    product = item.product
    product.stock += item.quantity
    product.save()

    order = item.order
    item.delete()

    # Si el carrito quedó vacío
    if not order.items.exists():
        return redirect("products:cart")

    return redirect("products:cart")



# CHECKOUT


@login_required
@transaction.atomic
def checkout(request, order_id):
    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user,
        status=Order.CART
    )

    if not order.items.exists():
        messages.error(request, "Tu carrito está vacío")
        return redirect("products:cart")

    order.status = Order.COMPLETED
    order.save()

    messages.success(request, "Compra realizada con éxito")

    return redirect("products:my_orders")



# VISTA CARRITO


@login_required
def cart_view(request):
    order = (
        Order.objects
        .filter(user=request.user, status=Order.CART)
        .prefetch_related("items__product")
        .first()
    )

    return render(request, "products/cart.html", {
        "order": order
    })
