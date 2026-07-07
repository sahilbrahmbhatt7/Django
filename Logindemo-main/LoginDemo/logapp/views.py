from django.shortcuts import render,redirect
from django.contrib.auth.models import User

# Create your views here.
def register(request):
	return render(request,'register.html')
def savereg(request):
	username=request.POST['username']
	password=request.POST['password']
	email=request.POST['email']
	firstname=request.POST['firstname']
	user= User.objects.create(username=username,password=password,email=email,first_name=firstname)
	user.save()
	return render(request,'login.html')

def login(request):
	return render(request,'login.html')

def loginchk(request):
	username=request.POST['username']
	password=request.POST['password']
	user= User.objects.filter(username=username)
	if user:
		return render(request,'home.html')
	return render(request,'login.html')

def logout(request):
	return redirect('/login')


