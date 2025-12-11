from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib import auth

# Create your views here.
def accregister(request):
    if request.method=='POST':
        username=request.POST.get('username')
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        email=request.POST.get('email')
        password=request.POST.get('password')
        cpassword=request.POST.get('password1')
        if password==cpassword:
           if User.objects.filter(username=username).exists():
               messages.info(request,'This username already exists')
               return redirect('register0')
           elif User.objects.filter(email=email).exists():
               messages.info(request,'This email already exists')
               return redirect('accregister')
           else:
               user=User.objects.create_user(username=username,first_name=first_name,last_name=last_name
                                             ,email=email,password=password)
               user.save()
               return redirect('acclogin')
        else:
            messages.info(request,'This password is not matching')
            return redirect('accregister')
    return render(request,'accounts/accregister.html')

def accloginUser(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            auth.login(request,user)
            # return redirect('home') 
            return redirect('view-cart') 
        else:
            messages.info(request,'Please provide correct details')
            return redirect('login')
    return render(request,'accounts/acclogin.html')

def acclogoutUser(request):
    auth.logout(request)
    return redirect('acclogin')