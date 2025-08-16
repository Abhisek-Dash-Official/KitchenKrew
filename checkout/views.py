from django.shortcuts import render
from adminKitchen.models import MenuItem,OrderItem
from django.http import JsonResponse
import json 

# Create your views here.
def index(request):
    if(request.method == "POST"):
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        city = request.POST.get("city")
        pincode = request.POST.get("pincode")
        special_request = request.POST.get("special_Request")

        order_items = json.loads(request.POST.get("order_items")) 
        subtotal = request.POST.get("subtotal")
        delivery_charge = request.POST.get("delivery_charge")
        total_amount = request.POST.get("total_amount")

        order = OrderItem.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            pincode=pincode,
            special_Request=special_request,
            order_items=order_items,
            subtotal=subtotal,
            delivery_charge=delivery_charge,
            total_amount=total_amount
        )
        return JsonResponse({"success": True, "order_id": order.order_id})
    
    menu_items = MenuItem.objects.all().values('name', 'price', 'image')
    menu_items_json = json.dumps(list(menu_items), default=str)
        
    context = {
    'menu_Items': menu_items_json
        }
    return render(request, "checkout.html",context)

