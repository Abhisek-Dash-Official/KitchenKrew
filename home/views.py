from django.shortcuts import render
from adminKitchen.models import TrendingItem, PopularItem, SalesItem

# Create your views here.
def index(request):
    trending_items = TrendingItem.objects.all()[:6]
    popular_items = PopularItem.objects.all()[:6]
    sales_items = SalesItem.objects.all()[:6]
    context = {
        "trending_items": trending_items,
        "popular_items": popular_items,
        "sales_items": sales_items,
    }
    return render(request, "home.html",context)