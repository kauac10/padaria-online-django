from decimal import Decimal

from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Order, OrderItem, Product


def _cart_items(request):
    cart = request.session.get("cart", {})
    products = Product.objects.filter(id__in=cart.keys(), is_active=True)
    items = []
    total = Decimal("0.00")
    for product in products:
        try:
            quantity = max(1, int(cart.get(str(product.id), 1)))
        except (TypeError, ValueError):
            quantity = 1
        subtotal = product.price * quantity
        items.append({"product": product, "quantity": quantity, "subtotal": subtotal})
        total += subtotal
    return items, total


def home(request):
    products = Product.objects.filter(is_active=True, is_featured=True)[:4]
    return render(request, "loja/home.html", {"featured_products": products})


def product_list(request):
    products = Product.objects.filter(is_active=True)
    category = request.GET.get("categoria", "")
    query = request.GET.get("q", "").strip()
    if category:
        products = products.filter(category=category)
    if query:
        products = products.filter(name__icontains=query)
    return render(request, "loja/product_list.html", {
        "products": products,
        "categories": Product.CATEGORIES,
        "selected_category": category,
        "query": query,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    return render(request, "loja/product_detail.html", {"product": product})


@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    try:
        quantity = max(1, min(int(request.POST.get("quantity", 1)), 99))
    except (TypeError, ValueError):
        quantity = 1
    cart = request.session.get("cart", {})
    key = str(product.id)
    cart[key] = min(int(cart.get(key, 0)) + quantity, 99)
    request.session["cart"] = cart
    messages.success(request, f"{product.name} foi adicionado ao carrinho.")
    return redirect("loja:cart_detail")


def cart_detail(request):
    items, total = _cart_items(request)
    return render(request, "loja/cart.html", {"items": items, "total": total})


@require_POST
def cart_update(request, product_id):
    cart = request.session.get("cart", {})
    key = str(product_id)
    if key in cart:
        try:
            quantity = int(request.POST.get("quantity", 1))
        except (TypeError, ValueError):
            quantity = 1
        if quantity <= 0:
            cart.pop(key, None)
        else:
            cart[key] = min(quantity, 99)
        request.session["cart"] = cart
    return redirect("loja:cart_detail")


@require_POST
def cart_remove(request, product_id):
    cart = request.session.get("cart", {})
    cart.pop(str(product_id), None)
    request.session["cart"] = cart
    messages.info(request, "Produto removido do carrinho.")
    return redirect("loja:cart_detail")


def checkout(request):
    items, total = _cart_items(request)
    if not items:
        messages.warning(request, "Adicione pelo menos um produto antes de finalizar o pedido.")
        return redirect("loja:product_list")

    errors = []
    form_data = {"customer_name": "", "phone": "", "delivery_type": "retirada", "address": "", "notes": ""}
    if request.method == "POST":
        form_data = {key: request.POST.get(key, "").strip() for key in form_data}
        if not form_data["customer_name"]:
            errors.append("Informe seu nome.")
        if not form_data["phone"]:
            errors.append("Informe um telefone para contato.")
        if form_data["delivery_type"] not in ("retirada", "entrega"):
            errors.append("Escolha uma forma de recebimento valida.")
        if form_data["delivery_type"] == "entrega" and not form_data["address"]:
            errors.append("Informe o endereço para entrega.")

        if not errors:
            with transaction.atomic():
                order = Order.objects.create(
                    customer_name=form_data["customer_name"],
                    phone=form_data["phone"],
                    delivery_type=form_data["delivery_type"],
                    address=form_data["address"] if form_data["delivery_type"] == "entrega" else "",
                    notes=form_data["notes"],
                    total=total,
                )
                OrderItem.objects.bulk_create([
                    OrderItem(
                        order=order,
                        product=item["product"],
                        product_name=item["product"].name,
                        unit_price=item["product"].price,
                        quantity=item["quantity"],
                    ) for item in items
                ])
            request.session["cart"] = {}
            messages.success(request, "Pedido enviado! A padaria já pode recebê-lo.")
            return redirect("loja:order_success", code=order.code)

    return render(request, "loja/checkout.html", {
        "items": items, "total": total, "errors": errors, "form_data": form_data,
    })


def order_success(request, code):
    order = get_object_or_404(Order.objects.prefetch_related("items"), code=code)
    return render(request, "loja/order_success.html", {"order": order})
