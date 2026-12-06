def cart_summary(request):
    """Disponibiliza a quantidade de itens do carrinho em todos os templates."""
    cart = request.session.get("cart", {})
    try:
        count = sum(int(quantity) for quantity in cart.values())
    except (TypeError, ValueError):
        count = 0
    return {"cart_count": count}
