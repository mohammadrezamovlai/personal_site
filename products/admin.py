from django.contrib import admin
from .models import Products


@admin.register(Products)
class ProductsAdmin(admin.ModelAdmin):
    list_display=['id','title','description','avatar','is_enable','update_time']
    list_filter=['id','is_enable']