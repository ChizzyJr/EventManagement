from django.shortcuts import render, redirect
from . models import *
from . forms import UserProfile
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages



# Create your views here.
def dashboard(request):
    user = request.user
    # user = 'hello'
    context = {
        user: 'user'
    }
    return render(request, 'users/dashboard.html', context)


# registering
def register(request):
    forms =UserProfile

    if request.user.is_authenticated:
        return redirect ('dashboard')
    
    if request.method == 'POST':
        forms = UserProfile(request.POST, request.FILES)

        if forms.is_valid():
            username = forms.cleaned_data.get('username')
            email = forms.cleaned_data.get('email')
            password = forms.cleaned_data.get('password1')
            password2 = forms.cleaned_data.get('password2')

            if password != password2:
                messages.warning(request, "Passwords do not match")
                return redirect('register')
            if User.objects.filter(username = username).exists():
                messages.warning(request, "Username already exists")
                return redirect('register')
            if User.objects.filter(email = email).exists():
                messages.warning(request, "Email already exists")
                return redirect('register')
            user = User.objects.create_user(username, email, password)
            forms = forms.save(commit=False)
            forms.user = user
            forms.save()
            messages.success(request, "Registration Successful")
            return redirect('login')
        
    context = {
        'forms':forms
    }
    return render (request, 'users/register.html', context)

# login here
def loginuser(request):
    if request.user.is_authenticated:
        return redirect ('dashboard')
    if request.method == 'POST':
        username = request.POST.get('unname')
        password = request.POST.get('pwd')

        user = authenticate(username=username, password=password)
        if user is not None:
            login(request,user)
            messages.success(request, f'Welcome back, {username}')
            return redirect ('dashboard')
        
        else:
            messages.warning(request, 'Invalid Username or Password.')
            return redirect ('login')
        
        
    return render (request, 'users/login.html')

# logout
def logoutuser(request):
    logout(request)
    messages.success(request, f'Logged out successfully!')
    return redirect ('login')