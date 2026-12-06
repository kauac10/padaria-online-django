from django.contrib import admin
from .models import Order, OrderItem, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "is_active", "is_featured")
    list_filter = ("category", "is_active", "is_featured")
    search_fields = ("name", "description")
    list_editable = ("price", "is_active", "is_featured")
    prepopulated_fields = {"slug": ("name",)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "product_name", "unit_price", "quantity")
    can_delete = False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("code", "customer_name", "phone", "delivery_type", "total", "status", "created_at")
    list_filter = ("status", "delivery_type", "created_at")
    search_fields = ("code", "customer_name", "phone")
    list_editable = ("status",)
    readonly_fields = ("code", "created_at", "total")
    inlines = (OrderItemInline,)

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser
