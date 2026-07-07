
from django.shortcuts import render, redirect
from .models import employee

# READ
def show(request):
    data = employee.objects.all()
    return render(request, "show.html", {"data": data})

# ADD PAGE
def add(request):
    return render(request, "add.html")

# INSERT
def insert(request):
    if request.method == "POST":
        name = request.POST.get("name")
        salary = request.POST.get("salary")
        department = request.POST.get("department")

        # Validation
        if name == "" or not salary.isdigit():
            return redirect('/add/')

        employee.objects.create(name=name, salary=salary, department=department)
        return redirect('/')

# DELETE
def delete(request, id):
    data = employee.objects.get(id=id)
    data.delete()
    return redirect('/')

# EDIT PAGE
def edit(request, id):
    data = employee.objects.get(id=id)
    return render(request, "edit.html", {"data": data})

# UPDATE
def update(request, id):
    data = employee.objects.get(id=id)
    if request.method == "POST":
        data.name = request.POST.get("name")
        data.salary = request.POST.get("salary")
        data.department = request.POST.get("department")
        data.save()
        return redirect('/')
