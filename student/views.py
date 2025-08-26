from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from .forms import StudentUserCreationForm


# Create your views here.


def homepage(request):
    return render(request,'home.html')

def register_view(request):
    if request.method == 'POST':
        form = StudentUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful. Welcome!")
            return redirect('dashboard')
        else:
            for field in form:
                for error in field.errors:
                    messages.error(request, f"{field.label}: {error}")
            for error in form.non_field_errors():
                messages.error(request, error)
    else:
        form = StudentUserCreationForm()
    return render(request, 'register.html', {'form': form})


def loginpage(request):
    form = AuthenticationForm()
    if request.method =='POST':
        form= AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username= form.cleaned_data.get('username')
            password= form.cleaned_data.get('password')
            user=authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(f'Welcome, {username} ')
                return redirect('dashboard')
            else:
                messages.error('Invalid Username or Password')

    else:
        user=AuthenticationForm()
    return render(request, 'login.html', {'form': form})

@login_required
def dashboard(request):
    attendance = {
        'math': 95,
        'science': 88,
        'history': 92,
    }
    grades = {
        'math': 'A',
        'science': 'B+',
        'history': 'A-',
    }
    context = {
        'attendance': attendance,
        'grades': grades,
    }
    return render(request, 'dashboard.html', context)

def logout(request):
    return redirect ('home')