from uuid import uuid4

from django.db import models
from django.utils.text import slugify


class Product(models.Model):
    CATEGORIES = [
        ("paes", "Pães"),
        ("bolos", "Bolos e doces"),
        ("salgados", "Salgados"),
        ("bebidas", "Bebidas"),
    ]

    name = models.CharField("nome", max_length=120)
    slug = models.SlugField("endereço amigável", max_length=140, unique=True, blank=True)
    category = models.CharField("categoria", max_length=20, choices=CATEGORIES, default="paes")
    description = models.TextField("descrição", blank=True)
    price = models.DecimalField("preço", max_digits=8, decimal_places=2)
    icon = models.CharField("ícone", max_length=8, default="🥖", help_text="Emoji usado na vitrine")
    is_active = models.BooleanField("disponível", default=True)
    is_featured = models.BooleanField("destacar na página inicial", default=False)
    created_at = models.DateTimeField("cadastrado em", auto_now_add=True)

    class Meta:
        ordering = ["category", "name"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name) or "produto"
            candidate = base_slug
            counter = 2
            while Product.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{counter}"
                counter += 1
            self.slug = candidate
        super().save(*args, **kwargs)


class Order(models.Model):
    STATUS_CHOICES = [
        ("novo", "Novo"),
        ("preparando", "Em preparação"),
        ("pronto", "Pronto para retirada/entrega"),
        ("concluido", "Concluído"),
        ("cancelado", "Cancelado"),
    ]
    DELIVERY_CHOICES = [("retirada", "Retirada na padaria"), ("entrega", "Entrega")]

    code = models.CharField("código do pedido", max_length=12, unique=True, editable=False)
    customer_name = models.CharField("nome do cliente", max_length=120)
    phone = models.CharField("telefone", max_length=25)
    delivery_type = models.CharField("forma de recebimento", max_length=12, choices=DELIVERY_CHOICES)
    address = models.CharField("endereço", max_length=240, blank=True)
    notes = models.TextField("observações", blank=True)
    total = models.DecimalField("total do pedido", max_digits=9, decimal_places=2, default=0)
    status = models.CharField("status", max_length=12, choices=STATUS_CHOICES, default="novo")
    created_at = models.DateTimeField("realizado em", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "pedido"
        verbose_name_plural = "pedidos"

    def __str__(self):
        return f"Pedido {self.code} - {self.customer_name}"

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = uuid4().hex[:10].upper()
        super().save(*args, **kwargs)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items", verbose_name="pedido")
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name="produto")
    product_name = models.CharField("nome do produto no pedido", max_length=120)
    unit_price = models.DecimalField("preço unitário", max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField("quantidade")

    class Meta:
        verbose_name = "item do pedido"
        verbose_name_plural = "itens do pedido"

    def __str__(self):
        return f"{self.quantity} x {self.product_name}"

    @property
    def subtotal(self):
        return self.unit_price * self.quantity
