from datetime import date

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Medicine


@login_required(login_url='login')
def add_medicine(request):
    if request.method == 'POST':
        medicine_name = request.POST.get('medicine_name', '').strip()
        dosage = request.POST.get('dosage', '').strip()
        reminder_time = request.POST.get('reminder_time', '').strip()
        start_date = request.POST.get('start_date', '').strip()
        end_date = request.POST.get('end_date', '').strip()

        if not all([medicine_name, dosage, reminder_time, start_date, end_date]):
            messages.error(request, 'Please fill in all fields.')
        else:
            Medicine.objects.create(
                user=request.user,
                medicine_name=medicine_name,
                dosage=dosage,
                reminder_time=reminder_time,
                start_date=start_date,
                end_date=end_date,
            )
            messages.success(request, f'Medicine "{medicine_name}" added successfully!')
            return redirect('medicine_list')

    return render(request, 'medicines/add_medicine.html')


@login_required(login_url='login')
def medicine_list(request):
    today = date.today()
    medicines = Medicine.objects.filter(user=request.user)
    context = {
        'medicines': medicines,
        'today': today,
    }
    return render(request, 'medicines/medicine_list.html', context)


@login_required(login_url='login')
def edit_medicine(request, medicine_id):
    medicine = get_object_or_404(Medicine, pk=medicine_id, user=request.user)

    if request.method == 'POST':
        medicine_name = request.POST.get('medicine_name', '').strip()
        dosage = request.POST.get('dosage', '').strip()
        reminder_time = request.POST.get('reminder_time', '').strip()
        start_date = request.POST.get('start_date', '').strip()
        end_date = request.POST.get('end_date', '').strip()

        if not all([medicine_name, dosage, reminder_time, start_date, end_date]):
            messages.error(request, 'Please fill in all fields.')
        else:
            medicine.medicine_name = medicine_name
            medicine.dosage = dosage
            medicine.reminder_time = reminder_time
            medicine.start_date = start_date
            medicine.end_date = end_date
            medicine.save()

            messages.success(request, f'Medicine "{medicine_name}" updated successfully!')
            return redirect('medicine_list')

    return render(request, 'medicines/edit_medicine.html', {'medicine': medicine})


@login_required(login_url='login')
def medicine_details(request, medicine_id):
    medicine = get_object_or_404(Medicine, pk=medicine_id, user=request.user)
    return render(request, 'medicines/medicine_details.html', {'medicine': medicine})


@login_required(login_url='login')
def delete_medicine(request, medicine_id):
    medicine = get_object_or_404(Medicine, pk=medicine_id, user=request.user)
    if request.method == 'POST':
        medicine_name = medicine.medicine_name
        medicine.delete()
        messages.success(request, f'Medicine "{medicine_name}" deleted successfully!')

    return redirect('medicine_list')

