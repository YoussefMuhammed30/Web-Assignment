from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout 
from app.forms.auth import SignupForm, LoginForm

def index(request):
    if request.user.is_authenticated:
        return redirect_user_based_on_role(request)
    
    return render(request, 'index.html')

def user_signup(request):
    if request.user.is_authenticated:
        return redirect_user_based_on_role(request)
    
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.is_staff = form.cleaned_data['is_staff']
            user.save()
            return redirect('login')
    else:
        form = SignupForm()

    return render(request, 'signup.html', { 'form': form })

def user_login(request):
    if request.user.is_authenticated:
        return redirect_user_based_on_role(request)
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)    
                return redirect_user_based_on_role(request)
            else:
                form.add_error(None, 'Invalid username or password')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form })

def user_logout(request):
    logout(request)
    return redirect('login')

def redirect_user_based_on_role(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('adminAllTasks')
        return redirect('teacherAfterLogin') 
    return redirect('login')