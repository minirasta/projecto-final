from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "price")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "status", "created")
    list_filter = ("status",)
    search_fields = ("user__username",)
    inlines = [OrderItemInline]
    readonly_fields = ("created",)