from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

User = get_user_model()


def login_view(request):
    if request.user.is_authenticated:
        return redirect('user_dashboard')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('user_dashboard')
        messages.error(request, 'Invalid email or password.')

    return render(request, 'users/login.html')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('user_dashboard')

    if request.method == 'POST':
        fullname = request.POST.get('fullname', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        accept_terms = request.POST.get('accept_terms')

        if not accept_terms:
            messages.error(request, 'Please accept the Terms & Conditions before registering.')
        elif password != confirm_password:
            messages.error(request, 'Passwords do not match.')
        elif not email or not password:
            messages.error(request, 'Please provide a valid email and password.')
        elif User.objects.filter(username=email).exists():
            messages.error(request, 'An account with this email already exists.')
        else:
            user = User.objects.create_user(username=email, email=email, password=password)
            if fullname:
                user.first_name = fullname
                user.save()
            login(request, user)
            return redirect('user_dashboard')

    return render(request, 'users/register.html')


@login_required(login_url='login')
def profile_view(request):
    from .models import Profile

    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        profile = Profile.objects.create(user=request.user)

    if request.method == "POST":

        # Delete Image
        if "delete_image" in request.POST:
            if profile.image:
                profile.image.delete(save=False)
                profile.image = None
                profile.save()

            messages.success(request, "Profile image deleted successfully.")
            return redirect("profile")

        # Update Profile
        fullname = request.POST.get("fullname", "").strip()
        email = request.POST.get("email", "").strip().lower()

        user = request.user

        if fullname:
            user.first_name = fullname

        if email:
            user.email = email
            user.username = email

        user.save()

        if "profile_image" in request.FILES:
            profile.image = request.FILES["profile_image"]
            profile.save()

        messages.success(request, "Profile updated successfully.")
        return redirect("profile")

    return render(request, "users/profile.html")

def logout_view(request):
    logout(request)
    messages.success(request, 'You have logged out successfully.')
    return redirect('home')


def forgot_password_view(request):
    return render(request, 'users/forgot_password.html')


@login_required(login_url='login')
def water_intake_view(request):
    # Get user's profile and water goal
    profile = request.user.profile
    
    if request.method == 'POST':
        water_goal = request.POST.get('water_goal', '2.0')
        try:
            profile.water_goal = float(water_goal)
            profile.save()
            messages.success(request, f'Water goal updated to {profile.water_goal}L per day.')
        except ValueError:
            messages.error(request, 'Please enter a valid number.')
        return redirect('water_intake')
    
    return render(request, 'users/water_intake.html', {'water_goal': profile.water_goal})