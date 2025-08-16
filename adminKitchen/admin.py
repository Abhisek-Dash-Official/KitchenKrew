from django.contrib import admin
from .models import MenuItem,TrendingItem,PopularItem,SalesItem,OrderItem,ContactItem

# Register your models here.

##  Menu Items
@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name','image','description', 'price', 'rate', 'reviews','stock')
    search_fields = ('name', 'description')
    list_filter = ('name','price', 'rate','stock')

##  Trending Items
@admin.register(TrendingItem)
class TrendingItemAdmin(admin.ModelAdmin):
    list_display = ('name','image','description', 'price', 'rate', 'reviews','stock')
    search_fields = ('name', 'description')
    list_filter = ('name','price', 'rate','stock')

##  Popular Items
@admin.register(PopularItem)
class PopulartemAdmin(admin.ModelAdmin):
    list_display = ('name','image','description', 'price', 'rate', 'reviews','stock')
    search_fields = ('name', 'description')
    list_filter = ('name','price', 'rate','stock')

##  Sales Items
@admin.register(SalesItem)
class SalesItemAdmin(admin.ModelAdmin):
    list_display = ('name','image','description', 'price', 'rate', 'reviews','stock')
    search_fields = ('name', 'description')
    list_filter = ('name','price', 'rate','stock')

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order_id','full_name','email', 'phone', 'address', 'city','pincode','special_Request','order_items','subtotal','delivery_charge','total_amount','order_date')
    search_fields = ('order_id', 'full_name','email')
    list_filter = ('order_id','full_name', 'email')

@admin.register(ContactItem)
class ContactItemAdmin(admin.ModelAdmin):
    list_display = ('contact_id','full_name','email', 'phone', 'subject', 'message','contact_date')
    search_fields = ('contact_id', 'full_name','email')
    list_filter = ('contact_id','full_name', 'email')




