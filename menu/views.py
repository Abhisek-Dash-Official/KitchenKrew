from django.shortcuts import render
from adminKitchen.models import MenuItem

# Create your views here.
def index(request):
    menu = MenuItem.objects.all()
    context = {
        "menu":menu
    }
    return render(request, "menu.html",context)
