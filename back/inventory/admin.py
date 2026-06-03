from django.contrib import admin

from .models import Product, StockMovement


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('name', 'category', 'quantity', 'minimum_stock', 'updated_at')
	search_fields = ('name', 'category', 'material')
	list_filter = ('category',)


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
	list_display = ('product', 'movement_type', 'quantity', 'movement_date', 'responsible', 'resulting_stock')
	search_fields = ('product__name', 'responsible__username')
	list_filter = ('movement_type', 'movement_date')

# Register your models here.
