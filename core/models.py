from django.conf import settings
from django.db import models
from products.models import Product
from django.contrib.auth.models import User

User = settings.AUTH_USER_MODEL


class Order(models.Model):
    CART = "cart"
    PENDING = "pending"
    PAID = "paid"
    CANCELED = "canceled"
    COMPLETED = "COMPLETED"

    STATUS_CHOICES = [
        (CART, "Carrito"),
        (PENDING, "Pendiente"),
        (PAID, "Pagado"),
        (CANCELED, "Cancelado"),
        (COMPLETED, "Completada"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=CART
    )
    created = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Orden #{self.id} - {self.user}"

    def get_total(self):
        return sum(item.get_subtotal() for item in self.items.all())
    
    def calculate_total(self):
        return sum(
            item.price * item.quantity
            for item in self.items.all()
        )

class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        related_name="items",
        on_delete=models.CASCADE
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.product} x {self.quantity}"

    def get_subtotal(self):
        return self.quantity * self.price
