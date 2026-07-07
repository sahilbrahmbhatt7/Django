# student/views.py
from django.shortcuts import render, redirect
from .models import Student

def home(request):
    data = Student.objects.all()
    return render(request, 'home.html', {'data': data})
    return render(request, 'home.html')

def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        email = request.POST['email']
        Student.objects.create(name=name, age=age, email=email)
        return redirect('/')
    return render(request, 'add.html')

def delete_student(request, id):
    data = Student.objects.get(id=id)
    data.delete()
    return redirect('/')
