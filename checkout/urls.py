
from django.urls import path
from checkout import views

urlpatterns = [
    path("",views.index,name="checkout")
]
