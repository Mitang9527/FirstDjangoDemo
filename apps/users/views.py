# Create your views here.
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib import messages


def register(request):
    success = False

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            success = True
            form = RegisterForm()
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form, 'success': success})

@login_required
def dashboard(request):
    return render(request, 'users/dashboard.html')