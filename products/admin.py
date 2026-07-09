from django.contrib import admin
from .models import Product, ProductVariant


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'category', 'store', 'created_at']
    list_filter = ['category', 'store', 'created_at']
    search_fields = ['name', 'description']
    inlines = [ProductVariantInline]
