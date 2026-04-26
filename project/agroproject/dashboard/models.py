from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now


# Create your models here.
CATEGORY = (
    ('Chicken', 'Chicken'),
    ('Duck', 'Duck'),
    ('Pig', 'Pig'),
    ('Buffalo', 'Buffalo'),
)#tuple of tuple


# Product Model
class Product(models.Model): #inherits from models package
    name = models.CharField(max_length= 100, null=True)
    category = models.CharField(max_length= 30, choices=CATEGORY, null=True)
    quantity = models.PositiveIntegerField(null=True)
    
    #change the name of the model
    class Meta:
        verbose_name_plural = 'Product'
    
    def __str__(self):
        return f'{self.name}-{self.quantity}' #name and quantity of product
    

# Order Model
class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    staff = models.ForeignKey(User, models.CASCADE, null=True)
    order_quantity = models.PositiveBigIntegerField(null=True)
    date = models.DateTimeField(auto_now_add= True)
    
    #change the name of the model
    class Meta:
        verbose_name_plural = 'Order'
    
    def __str__(self):

        return f'{self.product} ordered by {self.staff.username}'



