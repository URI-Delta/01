from django.shortcuts import render,redirect
from .forms import UserRegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout

from college.views import college_list 

# Create your views here.

def acc(request):
    return render(request,'acc.html')


def Signup_view(request):
    if request.method =="POST" :
        form= UserRegisterForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect(college_list)
    else:
        form = UserRegisterForm()
    return render(request,'signup.html',{'form':form})


def Login_view(request):
    if request.method =="POST":
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user= form.get_user()
            login(request,user)
            return redirect(college_list)
    else:
        form = AuthenticationForm()
    return render(request,'login.html',{'form':form})


@login_required
def Logout_view(request):
    logout(request)
    return redirect(college_list)