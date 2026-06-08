from django.contrib import admin
from django.urls import path, include

from django.shortcuts import render
from django.conf import settings
from django.conf.urls.static import static


def home(request):
    return render(request, 'index.html')


urlpatterns = [

    # Home Page
    path(
        '',
        home,
        name='home'
    ),

    # Django Admin
    path(
        'admin/',
        admin.site.urls
    ),

    # Users App
    path(
        'users/',
        include('users.urls')
    ),

    # Dashboard App
    path(
        'dashboard/',
        include('dashboard.urls')
    ),

    # Medicines App
    path(
        'medicines/',
        include('medicines.urls')
    ),

    # Reminders App
    path(
        'reminders/',
        include('reminders.urls')
    ),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)