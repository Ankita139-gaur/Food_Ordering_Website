from django.shortcuts import render,HttpResponse,redirect
from datetime import datetime
from home.models import Contact,CartItem
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
# Create your views here.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   
def index(request):
    context={
        "variable1":"Ankita is great",
        "variable2":"Somya is great"
    }
    return render(request,'index.html',context)
    # return HttpResponse("this is homepage")
def about(request):
    return render(request,'about.html')
    # return HttpResponse("this is about page")
def category(request):
    return render(request,'category.html')
    # return HttpResponse("this is services page")
def cart(request):
    return render(request,'cart.html')
    # return HttpResponse("this is cart")
def login(request):
    return render(request,'login.html')
def contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        text=request.POST.get('text')
        contact =Contact(name=name,email=email,phone=phone,text=text,date=datetime.today())
        contact.save()
        messages.success(request, "Message has been sent successfuly.")
    return render(request,'contact.html')
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user)
    cart_total = sum([item.total_price for item in cart_items])
    return render(request, 'cart.html', {'cart_items': cart_items, 'cart_total': cart_total})
    # return HttpResponse("this is contact page")
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("email")   # using email as username
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('/home')
        else:
            messages.error(request, "Invalid credentials!")
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('/login')