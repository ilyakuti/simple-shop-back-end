from django.contrib import admin
from .models import Product

# Register your models here.

class ProductAdmin (admin.ModelAdmin):
    search_fields = ["product_name"]
    list_display = ["product_name", "product_price"]
    list_editable = ["product_price"]

admin.site.register (Product, ProductAdmin)