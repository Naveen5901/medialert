from datetime import date

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from medicines.models import Medicine


@login_required(login_url='login')
def reminder_history(request):
    today = date.today()
    reminders = []

    medicines = Medicine.objects.filter(user=request.user).order_by('-updated_at')
    for medicine in medicines:
        if medicine.end_date < today:
            status = 'Completed'
        elif medicine.start_date > today:
            status = 'Upcoming'
        else:
            status = 'Active'

        reminders.append({
            'medicine': medicine.medicine_name,
            'date': f'{medicine.start_date} to {medicine.end_date}',
            'time': medicine.reminder_time.strftime('%H:%M'),
            'status': status,
        })

    return render(request, 'reminders/reminder_history.html', {'reminders': reminders})


@login_required(login_url='login')
def notifications(request):
    today = date.today()
    active_medicines = Medicine.objects.filter(
        user=request.user,
        start_date__lte=today,
        end_date__gte=today,
    )

    notifications = [
        {
            'message': f'Time to take {medicine.medicine_name} ({medicine.dosage}) at {medicine.reminder_time.strftime("%H:%M")}.',
            'created_at': today.strftime('%B %d, %Y'),
        }
        for medicine in active_medicines
    ]

    return render(request, 'reminders/notifications.html', {'notifications': notifications})


@login_required(login_url='login')
def missed_medicines(request):
    today = date.today()
    missed = []

    medicines = Medicine.objects.filter(user=request.user, end_date__lt=today).order_by('-end_date')
    for medicine in medicines:
        missed.append({
            'medicine': medicine.medicine_name,
            'date': f'{medicine.start_date} to {medicine.end_date}',
            'time': medicine.reminder_time.strftime('%H:%M'),
        })

    return render(request, 'reminders/missed_medicines.html', {'missed_medicines': missed})
