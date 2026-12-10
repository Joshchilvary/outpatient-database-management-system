from django.urls import path
from . import views
app_name = 'patients'

urlpatterns = [
    path('list/', views.patient_list, name='patient_list'),
    path('register/', views.register_patient, name='register_patient'),

]
