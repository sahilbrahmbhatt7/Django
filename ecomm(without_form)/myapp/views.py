from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Product

# REGISTER
def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'register.html')


# LOGIN
def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)  
            return redirect('home')

    return render(request, 'login.html')


# LOGOUT
def user_logout(request):
    logout(request)
    return redirect('login')


# HOME (READ)
def home(request):
    #products = Product.objects.filter(user=request.user)
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


# ADD PRODUCT
def add_product(request):
    if request.method == "POST":
        name = request.POST['name']
        price = request.POST['price']
        quantity = request.POST['quantity']

        Product.objects.create(
            #user=request.user,
            name=name,
            price=price,
            quantity=quantity
        )
        return redirect('home')

    return render(request, 'add_product.html')


# UPDATE PRODUCT
def update_product(request, id):
    product = Product.objects.get(id=id)

    if request.method == "POST":
        product.name = request.POST['name']
        product.price = request.POST['price']
        product.quantity = request.POST['quantity']
        product.save()
        return redirect('home')

    return render(request, 'update_product.html', {'p': product})


# DELETE PRODUCT
def delete_product(request, id):
    product = Product.objects.get(id=id)

    if request.method == "POST":
        product.delete()
        return redirect('home')

    return render(request, 'delete_product.html', {'p': product})
