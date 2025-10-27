from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

def home(req):
    return render(req, 'home.html')

def signup(req):
    if req.method == 'POST':
        username = req.POST.get('username')
        password = req.POST.get('password')
        confirm = req.POST.get('confirm')

        if password == confirm:
            if User.objects.filter(username=username).exists():
                messages.error(req, "Username already exists")
            else:
                User.objects.create_user(username=username, password=password)
                messages.success(req, "Account created successfully! Please login")
                return redirect('login')
            
        else:
            messages.error(req, "Passwords do not match")
    return render(req, 'signup.html')


def user_login(req):
    if req.method == "POST":
        username = req.POST.get('username')
        password = req.POST.get('password')
        user = authenticate(req, username=username, password=password)
        if user is not None:
            login(req, user)
            messages.success(req, f"Welcome back, {username}!")
            return redirect('home')
        else:
            messages.error(req, "Invalid username or password")
    return render(req, 'login.html')


def user_logout(req):
    logout(req)
    # Clear all previous messages
    storage = messages.get_messages(req)
    storage.used = True
    messages.success(req, "You have been logged out successfully!")
    return redirect('login')