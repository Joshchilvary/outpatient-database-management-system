from django.urls import path
from . import views
app_name = 'doctors'

urlpatterns = [
    path('add/', views.add_doctor, name='add_doctor'),
    path('list/', views.doctor_list, name='doctor_list'),
    path('edit/<int:doctor_id>/', views.edit_doctor, name='edit_doctor'),
]
