from django.shortcuts import render
from adminKitchen.models import ContactItem
from django.http import JsonResponse

# Create your views here.
def index(request):
    if(request.method == "POST"):
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        contact = ContactItem.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            subject=subject,
            message=message,
        )
        return JsonResponse({"success": True, "order_id": contact.contact_id})
    
    return render(request, "contact.html")
