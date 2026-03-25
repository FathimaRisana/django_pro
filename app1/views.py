from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import auth, messages
import random
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth import login as auth_login
from .models import *
from django.contrib.auth.decorators import login_required





# Create your views here.

def register_new(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():

            return redirect('register_new')
        elif User.objects.filter(email=email).exists():
            return redirect('register_new')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()

            return redirect('send_otp')
    else:
        return render(request, 'register_new.html')


def login_new(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request,user)
            return redirect('/')
        else:
            return redirect('login_new')
    return render(request, 'login_new.html')





def send_otp(request):
    if request.method=="POST":
        email=request.POST.get("email")
        otp=str(random.randint(100000,200000))
        request.session['otp']=otp
        request.session['email']=email
        send_mail(
            "your otp code",
            f"your otp is:{otp}",
            'djangopython305@gmail.com',
            [email],
        )
        return redirect("verify_otp")
    return render(request,"send_otp.html")

def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        saved_otp = request.session.get("otp")
        if entered_otp == saved_otp:
            return redirect("/")
        else:
            return render(request, "verify_otp.html")
    return render(request, "verify_otp.html")


# def addtocart(request):
#     if request.method == "POST":
#         if request.user.is_authenticated:
#             prod_id = int(request.POST.get('product_id'))
#             product_check = Product.objects.get(id=prod_id)
#             if (product_check):
#                 if (Cart.objects.filter(user=request.user.id, product_id=prod_id)):
#                     return JsonResponse({'status': "product already in cart"})
#                 else:
#                     prod_qty = int(request.POST.get('product_qty'))
#                     if product_check.quntity >= prod_qty:
#                         Cart.objects.create(user=request.user, product_id=prod_id, product_qty=prod_qty)
#                         return JsonResponse({'status': "product added successfully"})
#                     else:
#                         return JsonResponse({'status': "Only " + str(product_check.quntity) + " quantity avilable"})
#             else:
#                 return JsonResponse({'status': "no such product found"})
#         else:
#             return JsonResponse({'status': "Login to continue"})
#
#     return redirect('/')


# @login_required(login_url='login_new')
# def cart(request):
#     # cart = CartItem.objects.filter(user=request.user)
#
#     return render(request, "cart.html", {"cart": cart})



def home(request):
    return render(request, "home.html")
from django.shortcuts import render,get_object_or_404,redirect
from .models import Product,CartItem
from django.views.decorators.http import require_POST



def product_list(request):
    products = Product.objects.all()
    return render(request,'product.html',{'products':products})


@login_required (login_url='login_new')
def add_to_cart(request,product_id):
    if request.method == "POST":
        product = get_object_or_404(Product, id=product_id)
        quantity = request.POST.get('quantity')
        cart_item, created = CartItem.objects.get_or_create(product=product)
        if not created:
            cart_item.quantity += quantity
        else:
            cart_item.quantity = quantity
        cart_item.save()

        return redirect('view_cart')
    else:
        return redirect('register_new')
    return redirect('view_cart')




def view_cart(request):
    cart_items = CartItem.objects.filter()
    total_price=sum(item.get_total_price() for item in cart_items)
    return render(request,'cart.html',{'cart_items': cart_items,'total_price':total_price})


from django.shortcuts import get_object_or_404,redirect

def remove_from_cart(request,item_id):
    cart_item = get_object_or_404(CartItem,id=item_id)
    cart_item.delete()
    return redirect('view_cart')

def logout(request):
    auth.logout(request)
    return redirect('login_new')