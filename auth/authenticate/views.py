from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def register(request):
    return render(request, 'register.html')


def savereg(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {"error": "username already exists"})

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )
        user.save()

        return redirect('/login/')


def login_view(request):
    return render(request, 'login.html')


def logincheck(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user is not None:
            login(request, user)
            return redirect('/home/')

        return render(request, 'login.html', {"error": "invalid credentials"})


@login_required
def home(request):
    return render(request, 'home.html')


@login_required
def logout_view(request):
    logout(request)
    return redirect('/login/')