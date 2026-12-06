from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from .models import Order, Product


class StoreFlowTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Pao frances", category="paes", description="Pao fresquinho.",
            price=Decimal("0.80"), icon="🥖", is_active=True, is_featured=True,
        )

    def test_home_loads(self):
        response = self.client.get(reverse("loja:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Seu pao quentinho")

    def test_product_catalog_loads(self):
        response = self.client.get(reverse("loja:product_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Pao frances")

    def test_add_product_to_cart(self):
        response = self.client.post(reverse("loja:cart_add", args=[self.product.id]), {"quantity": 2})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session["cart"][str(self.product.id)], 2)

    def test_checkout_creates_order(self):
        session = self.client.session
        session["cart"] = {str(self.product.id): 2}
        session.save()
        response = self.client.post(reverse("loja:checkout"), {
            "customer_name": "Cliente Teste",
            "phone": "61999990000",
            "delivery_type": "retirada",
            "address": "",
            "notes": "",
        })
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.first()
        self.assertEqual(order.total, Decimal("1.60"))
        self.assertRedirects(response, reverse("loja:order_success", args=[order.code]))
