from django.db import models

# Create your models here.
## Store Menu Items
class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="menu_images/")
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    rate = models.DecimalField(max_digits=2, decimal_places=1) 
    reviews = models.IntegerField()
    stock = models.IntegerField(default=1)

    def __str__(self):
        return self.name
    
## Store Trending Items
class TrendingItem(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="menu_images/")
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    rate = models.DecimalField(max_digits=2, decimal_places=1) 
    reviews = models.IntegerField()
    stock = models.IntegerField(default=1)

    def __str__(self):
        return self.name

## Store Popular Items
class PopularItem(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="menu_images/")
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    rate = models.DecimalField(max_digits=2, decimal_places=1) 
    reviews = models.IntegerField()
    stock = models.IntegerField(default=1)

    def __str__(self):
        return self.name
    
## Store Sales Items
class SalesItem(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="menu_images/")
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    rate = models.DecimalField(max_digits=2, decimal_places=1) 
    reviews = models.IntegerField()
    stock = models.IntegerField(default=1)

    def __str__(self):
        return self.name

## User's Orders
class OrderItem(models.Model):
    order_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True,null=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)
    special_Request = models.TextField(blank=True, null=True)
    
    order_items = models.JSONField()
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_charge = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    order_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Order {self.order_id} - {self.full_name}"

## User's Contact with us
class ContactItem(models.Model):
    contact_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True,null=True)
    phone = models.CharField(max_length=15,blank=True,null=True)
    subject = models.CharField(max_length=50)
    message = models.TextField()
    
    contact_date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Order {self.contact_id} - {self.full_name}"