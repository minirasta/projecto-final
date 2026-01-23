from core.models import Order

def cart_context(request):
    if request.user.is_authenticated:
        return {
            "cart": Order.objects.filter(
                user=request.user,
                status=Order.CART
            ).first()
        }
    return {}
