from django.contrib import admin
from .models import Product, Order
from django.contrib.auth.models import Group #importing Group from admin pannel


# Change the title of your admin pannel
admin.site.site_header = 'NepAgro Dashboard'


# Display in table format in admin pannel for Product
class ProductAdmin(admin.ModelAdmin): 
    list_display = ('name', 'category', 'quantity',)
    list_filter = ['category']
    

# Register your models here.
admin.site.register(Product, ProductAdmin)
# admin.site.unregister(Group) #removing Group from admin pannel
admin.site.register(Order)