from django.db import models

# Create your models here.

class Products(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    descriptions = models.TextField(null=False, blank=False)
    image= models.ImageField(upload_to='img/%y/%m/%d' , null=False , blank=False)
    price = models.IntegerField(null=False , blank=False)
    stock = models.IntegerField(default=1)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    

class OrderO(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE , default=True)
    full_name = models.CharField(max_length=100 , null=False , blank=False)
    phone_number = models.IntegerField(null=False, blank=False)
    quantity = models.IntegerField(null=False, blank=False)
    Shipping_Address = models.CharField(max_length=500 , null=False, blank=False)
    Order_Notes = models.TextField() 
    def __str__(self):
        return self.full_name
    
