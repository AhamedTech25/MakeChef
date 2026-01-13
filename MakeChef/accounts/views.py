from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# ---------- ROOT REDIRECT VIEW ----------
def root_redirect_view(request):
    if request.user.is_authenticated:
        return redirect('recipes:home')
    return redirect('accounts:login')


# ---------- SIGNUP VIEW ----------
def signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not email or not password:
            messages.error(request, "All fields are required")
            return redirect('accounts:signup')

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('accounts:signup')

        # Email-aye username-aa save pannrom
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        login(request, user)
        return redirect('recipes:home')

    return render(request, 'accounts/signup.html')


# ---------- LOGIN VIEW ----------
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")   # 👈 must match input name
        password = request.POST.get("password")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('recipes:home')
        else:
            messages.error(request, "Invalid email or password")

    return render(request, 'accounts/login.html', {'hide_nav_footer': True})


# ---------- LOGOUT VIEW ----------
def logout_view(request):
    logout(request)
    return redirect('accounts:login')