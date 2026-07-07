from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Book

# ---------- AUTH ----------


def register(request):                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              
    return render(request, 'register.html')


def savereg(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {"error": "Username already exists"})

        user = User.objects.create_user(username=username, password=password, email=email)
        user.save()
        return redirect('/login/')


def login_view(request):
    return render(request, 'login.html')


def logincheck(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)
            return redirect('/home/')

        return render(request, 'login.html', {"error": "Invalid credentials"})


@login_required
def home(request):
    return render(request, 'home.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')


# ---------- CRUD ----------

@login_required
def add_book(request):
    if request.method == "POST":
        Book.objects.create(
            name=request.POST['name'],
            author=request.POST['author'],
            price=request.POST['price'],
            stock=request.POST['stock']
        )
        return redirect('/books/')
    return render(request, 'add_book.html')


@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {"books": books})


@login_required
def edit_book(request, id):
    book = Book.objects.get(id=id)

    if request.method == "POST":
        book.name = request.POST['name']
        book.author = request.POST['author']
        book.price = request.POST['price']
        book.stock = request.POST['stock']
        book.save()
        return redirect('/books/')

    return render(request, 'edit_book.html', {"book": book})


@login_required
def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books/')