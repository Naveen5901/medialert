from django.urls import path
from . import views


urlpatterns = [

    path(
        'history/',
        views.reminder_history,
        name='reminder_history'
    ),

    path(
        'notifications/',
        views.notifications,
        name='notifications'
    ),

    path(
        'missed/',
        views.missed_medicines,
        name='missed_medicines'
    ),

]