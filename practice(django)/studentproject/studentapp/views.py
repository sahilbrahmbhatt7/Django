from django.shortcuts import render, redirect
from .models import Student

# SHOW + SEARCH
def show(request):
    search = request.GET.get('search')

    if search:
        data = Student.objects.filter(name__icontains=search)
    else:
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

        if name == "":
            return redirect('/add/')

        Student.objects.create(name=name, age=age, email=email)
        return redirect('/')

# DELETE
def delete(request, id):
    data = Student.objects.get(id=id)
    data.delete()
    return redirect('/')

# EDIT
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