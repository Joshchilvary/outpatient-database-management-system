from django.contrib import admin
from django.urls import path, include
from patients import views as patient_views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', patient_views.home, name='home'),            # 👈 Landing page
    path('login/', auth_views.LoginView.as_view(template_name='patients/login.html'), name='login'),
    path('logout/', patient_views.logout_view, name='logout'),
    path('dashboard/', patient_views.dashboard, name='dashboard'),
    path('patients/', include('patients.urls')),
    path('doctors/', include('doctors.urls')),
    path('appointments/', include('appointments.urls')),
]
