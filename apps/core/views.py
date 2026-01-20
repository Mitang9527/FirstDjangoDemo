from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import login
from apps.users.forms import RegisterForm
from django.contrib.auth.forms import AuthenticationForm

@login_required
def home(request):
    login_form = AuthenticationForm(request, data=request.POST or None)
    register_form = RegisterForm(request.POST or None)

    # 登录处理
    if request.method == 'POST' and 'login_submit' in request.POST:
        if login_form.is_valid():
            user = login_form.get_user()
            login(request, user)
            return redirect('users:dashboard')  # 登录成功跳转

    # 注册处理
    if request.method == 'POST' and 'register_submit' in request.POST:
        if register_form.is_valid():
            register_form.save()
            return redirect('users:login')  # 注册成功可直接跳转登录

    context = {
        'login_form': login_form,
        'register_form': register_form,
    }
    return render(request, 'core/home.html', context)

def index(request):
    return render(request, 'core/home.html')
