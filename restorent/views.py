from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Order,Food

# Create your views here.

def home(req):
    return render(req,"restorent/home.html")

def menu(req):
    foods=Food.objects.all()
    return render(req,"restorent/menu.html",{"foods":foods})

def contact(req):
    return render(req,"restorent/contact.html")


def order(request,food_id):
    food=Food.objects.get(id=food_id)
    if request.method=="POST":
        customer_name=request.POST.get("customer_name")
        phone=request.POST.get("phone")
        quantity=request.POST.get("quantity")
        Order.objects.create(
            customer_name=customer_name,
            phone=phone,
            food_item=food,
            quantity=quantity
        )
        total=food.price*int(quantity)
        price=food.price

        
        return render(request,"restorent/success.html",{"n":"sanjay","customer_name":customer_name,"food":food,"quantity":quantity,"total":total,"price":price})
    
    return render(request,"restorent/order.html",{"food":food,})    
    

def success(req):
    return render(req,"restorent/success.html")    