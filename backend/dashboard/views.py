from datetime import date

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from medicines.models import Medicine
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect


@login_required(login_url='login')
def user_dashboard(request):
    today = date.today()
    total_medicines = Medicine.objects.filter(user=request.user).count()
    todays_reminders = Medicine.objects.filter(
        user=request.user,
        start_date__lte=today,
        end_date__gte=today,
    ).count()
    missed_medicines = Medicine.objects.filter(user=request.user, end_date__lt=today).count()
    water_intake = request.user.profile.water_goal

    context = {
        'total_medicines': total_medicines,
        'todays_reminders': todays_reminders,
        'missed_medicines': missed_medicines,
        'water_intake': water_intake,
    }
    return render(request, 'dashboard/user_dashboard.html', context)


@login_required(login_url='login')
def admin_dashboard(request):
    today = date.today()
    total_users = User.objects.count()
    total_medicines = Medicine.objects.count()
    active_reminders = Medicine.objects.filter(start_date__lte=today, end_date__gte=today).count()
    total_reports = Medicine.objects.filter(end_date__lt=today).count()

    context = {
        'total_users': total_users,
        'total_medicines': total_medicines,
        'active_reminders': active_reminders,
        'total_reports': total_reports,
    }
    return render(request, 'dashboard/admin_dashboard.html', context)

@login_required(login_url='login')
def user_management(request):
    users = User.objects.all()

    context = {
        'users': users,
    }

    return render(
        request,
        'dashboard/user_management.html',
        context
    )
@login_required(login_url='login')
def user_management(request):
    users = User.objects.all()

    return render(
        request,
        'dashboard/user_management.html',
        {
            'users': users
        }
    )

@login_required(login_url='login')
def view_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    return render(
        request,
        'dashboard/view_user.html',
        {
            'user_obj': user
        }
    )

@login_required(login_url='login')
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        user.first_name = request.POST.get('fullname')
        user.email = request.POST.get('email')

        user.save()

        messages.success(request, 'User updated successfully.')
        return redirect('user_management')

    return render(
        request,
        'dashboard/edit_user.html',
        {
            'user_obj': user
        }
    )


@login_required(login_url='login')
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.user.id == user.id:
        messages.error(request, 'You cannot delete your own account.')
        return redirect('user_management')

    user.delete()

    messages.success(request, 'User deleted successfully.')
    return redirect('user_management')