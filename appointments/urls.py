from django.urls import path
from . import views

app_name = 'appointments'
urlpatterns = [
    path('', views.appointment_list, name='appointment_list'),
    path('schedule/', views.schedule_appointment, name='schedule_appointment'),
    path('edit/<int:appointment_id>/', views.edit_appointment, name='edit_appointment'),
     path('delete/<int:appointment_id>/', views.delete_appointment, name='delete_appointment'),
]