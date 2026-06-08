from django.contrib import admin
from .models import Medicine


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('medicine_name', 'dosage', 'reminder_time', 'user', 'created_at')
    list_filter = ('created_at', 'start_date')
    search_fields = ('medicine_name', 'dosage')
    readonly_fields = ('created_at', 'updated_at')

