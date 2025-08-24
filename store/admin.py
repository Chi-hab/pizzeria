from django.contrib import admin
from .models import *
# Register your models here.

class OrderOAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'product', 'quantity', 'phone_number', 'get_price')

    def get_price(self, obj):
        return obj.product.price
    get_price.short_description = 'Price'

admin.site.register(Products)
admin.site.register(OrderO , OrderOAdmin)


