from django.urls import path
from . import views


urlpatterns = [

    path(
        'add/',
        views.add_medicine,
        name='add_medicine'
    ),

    path(
        'list/',
        views.medicine_list,
        name='medicine_list'
    ),

    path(
        'edit/<int:medicine_id>/',
        views.edit_medicine,
        name='edit_medicine'
    ),

    path(
        'details/<int:medicine_id>/',
        views.medicine_details,
        name='medicine_details'
    ),

    path(
        'delete/<int:medicine_id>/',
        views.delete_medicine,
        name='delete_medicine'
    ),

]