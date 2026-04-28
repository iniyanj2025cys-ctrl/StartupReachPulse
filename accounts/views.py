from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from datetime import datetime
from .models import CustomUser, StartupProfile, BusinessProfile


def landing_view(request):
    return render(request, 'landing.html')


def choose_role_view(request):
    return render(request, 'role.html')


def register_view(request):
    if request.method == 'POST':
        username   = request.POST.get('username', '').strip()
        email      = request.POST.get('email', '').strip()
        password1  = request.POST.get('password1', '')
        password2  = request.POST.get('password2', '')
        user_type  = request.POST.get('user_type', 'startup')
        first_name = request.POST.get('first_name', '').strip()
        last_name  = request.POST.get('last_name', '').strip()
        phone      = request.POST.get('phone', '').strip()

        role_redirect = f'/accounts/register/?role={user_type}'

        # ── Validations ──
        if not username or not email or not password1 or not password2:
            messages.error(request, 'Please fill in all required fields.')
            return redirect(role_redirect)

        if password1 != password2:
            messages.error(request, 'Passwords do not match!')
            return redirect(role_redirect)

        if len(password1) < 8:
            messages.error(request, 'Password must be at least 8 characters.')
            return redirect(role_redirect)

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken!')
            return redirect(role_redirect)

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return redirect(role_redirect)

        # ── Create Django User (stored in SQLite, used for auth) ──
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password1,          # Django hashes this automatically
            user_type=user_type,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
        )

        # ── Save extended profile to MongoDB ──
        if user_type == 'startup':
            StartupProfile(
                username=username,
                startup_name=request.POST.get('startup_name', ''),
                industry=request.POST.get('industry', ''),
                location=request.POST.get('location', ''),
                description=request.POST.get('description', ''),
                product_name=request.POST.get('product_name', ''),
                product_description=request.POST.get('product_description', ''),
                target_market=request.POST.get('target_market', ''),
                stage=request.POST.get('stage', ''),
                revenue_model=request.POST.get('revenue_model', ''),
                website=request.POST.get('website', ''),
                created_at=datetime.now(),
            ).save()

        elif user_type == 'business':
            BusinessProfile(
                username=username,
                business_name=request.POST.get('business_name', ''),
                industry=request.POST.get('industry', ''),
                location=request.POST.get('location', ''),
                business_type=request.POST.get('business_type', ''),
                business_size=request.POST.get('business_size', ''),
                years_in_business=request.POST.get('years_in_business', ''),
                availability=request.POST.get('availability', ''),
                preferences=request.POST.get('preferences', ''),
                description=request.POST.get('description', ''),
                website=request.POST.get('website', ''),
                created_at=datetime.now(),
            ).save()

        messages.success(request, f'Account created successfully! Welcome, {username}. Please login.')

        if user_type == 'business':
            return redirect('/accounts/login/?role=business')
        return redirect('/accounts/login/?role=startup')

    # ── GET: show registration form ──
    role = request.GET.get('role', 'startup')
    if role == 'business':
        return render(request, 'accounts/business_register.html')
    return render(request, 'accounts/startup_register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        role     = request.POST.get('user_type', 'startup')

        if not username or not password:
            error = 'Please enter both username and password.'
            template = 'accounts/business_login.html' if role == 'business' else 'accounts/startup_login.html'
            return render(request, template, {'error': error})

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.user_type == 'business':
                return redirect('business_dashboard')
            return redirect('dashboard')
        else:
            error = 'Invalid username or password.'
            template = 'accounts/business_login.html' if role == 'business' else 'accounts/startup_login.html'
            return render(request, template, {'error': error})

    # ── GET ──
    role = request.GET.get('role', 'startup')
    context = {}

    # Pass Django messages (e.g. "Account created!") to login page
    django_messages = messages.get_messages(request)
    for m in django_messages:
        if m.tags == 'success':
            context['success'] = str(m)
        elif m.tags == 'error':
            context['error'] = str(m)

    if role == 'business':
        return render(request, 'accounts/business_login.html', context)
    return render(request, 'accounts/startup_login.html', context)


def logout_view(request):
    logout(request)
    return redirect('login')


def profile_setup_view(request):
    return redirect('dashboard')