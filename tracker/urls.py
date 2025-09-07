from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_acc, name='register_acc'),
    path('login/', views.login_acc, name='login_acc'),
    path('logout/', views.logout_acc, name='logout_acc'),
    ### path('user/', views.userpage, name='userpage'),

    path('', views.job_list, name='job_list'),
    path('add/', views.add_job, name='add_job'),
    path('edit/<int:job_id>/', views.edit_job, name='edit_job'),
    path('delete/<int:job_id>/', views.delete_job, name='delete_job'),
    
]