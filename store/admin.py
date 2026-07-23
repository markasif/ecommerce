from django.contrib import admin
from django.db.models import Count
from django.utils.html import format_html
from urllib.parse import urlencode
from django.urls import reverse
from .models import (
    Product,
    Customer,
    Order,
    Address,
    Collection,
    cart,
    cartItem,
    orderItem,
)

admin.site.site_header = "Store Admin"
admin.site.index_title = "Admin"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'slug',
        'unit_price',
        'inventory_status',
        'collection',
        'created_at',
    ]
    list_editable = [
        'unit_price'
    ]
    search_fields = [
        'name',
        'slug',
        'description',
        'collection__title',
    ]
    @admin.display(ordering='inventory_count')
    def inventory_status(self,product):
        if product.inventory_count < 15 :
            count = 'low'
        elif product.inventory_count < 40:
            count = 'Medium'
        else:
            count = 'High'
        return count          

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = [
        'first_name',
        'last_name',
        'email',
        'phone',
        'membership',
        'total_orders'
    ]
    list_editable = [
        'membership'
    ]
    search_fields = [
        'first_name',
        'last_name',
        'email',
        'phone',
    ]
    @admin.display(ordering='total_orders')
    def total_orders(self,customer):
        return customer.total_orders
    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            total_orders = Count('orders')
        )

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'customer',
        'order_date',
        'status',
    ]
    search_fields = [
        'customer__first_name',
        'customer__last_name',
        'customer__email',
        'status',
    ]

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = [
        'customer',
        'street',
        'city',
        'state',
        'zip_code',
    ]
    search_fields = [
        'customer__first_name',
        'customer__last_name',
        'street',
        'city',
        'state',
        'zip_code',
    ]

@admin.register(Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'description',
        'featured_product',
        'products_count'
    ]
    search_fields = [
        'title',
        'description',
        'featured_product__name',
    ]
    
    @admin.display(ordering='products_count')
    def products_count(self,collection):
        url=(reverse('admin:store_product_changelist') + '?' + urlencode({
            'collection__id': str(collection.id)
        }))
        return format_html('<a href={}>{}</a>',url,collection.products_count)
    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            products_count = Count('products')
        )

@admin.register(cart)
class CartAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'created_at',
        'updated_at',
    ]
    search_fields = [
        'id',
    ]

@admin.register(cartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = [
        'cart',
        'product',
        'quantity',
    ]
    search_fields = [
        'cart__id',
        'product__name',
    ]

@admin.register(orderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = [
        'order',
        'product',
        'quantity',
        'unit_price',
    ]
    search_fields = [
        'order__id',
        'product__name',
    ]
