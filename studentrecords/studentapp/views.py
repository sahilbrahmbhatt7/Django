from django.shortcuts import render, redirect
from .models import Student

# READ
def show(request):
    data = Student.objects.all()
    return render(request, "show.html", {"data": data})

# ADD PAGE
def add(request):
    return render(request, "add.html")

# INSERT
def insert(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")

        Student.objects.create(name=name, age=age, email=email)
        return redirect('/')
    return redirect('/add/')

# DELETE
def delete(request, id):
    data = Student.objects.get(id=id)
    data.delete()
    return redirect('/')

# EDIT PAGE
def edit(request, id):
    data = Student.objects.get(id=id)
    return render(request, "edit.html", {"data": data})

# UPDATE
def update(request, id):
    data = Student.objects.get(id=id)
    if request.method == "POST":
        data.name = request.POST.get("name")
        data.age = request.POST.get("age")
        data.email = request.POST.get("email")
        data.save()
        return redirect('/')
    return redirect('/')
