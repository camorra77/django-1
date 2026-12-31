from django.contrib import admin
from core.models import Product, Categories
from django.utils.html import format_html

class ProductAdmin(admin.ModelAdmin):
    list_display = ['id','title','in_stock','price','image_preview']

    def image_preview(self,obj):
        return format_html('<img src="{}" width="50" />',obj.image.url) if obj.image else 'Nema slike'

    def in_stock(self, obj):
        return 'Yes' if obj.amount>=1 else 'No'

# Register your models here.

admin.site.register(Product, ProductAdmin)
admin.site.register(Categories)

