from django.urls import path
from . import views

urlpatterns = [

    path(
        'user/',
        views.user_dashboard,
        name='user_dashboard'
    ),

    path(
        'admin/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'user-management/',
        views.user_management,
        name='user_management'
    ),

    path(
        'user/view/<int:user_id>/',
        views.view_user,
        name='view_user'
    ),
    
    path(
        'user/edit/<int:user_id>/',
        views.edit_user,
        name='edit_user'
    ),

    path(
        'user/delete/<int:user_id>/',
        views.delete_user,
        name='delete_user'
    ),

]