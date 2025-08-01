"""
URL configuration for Balaji project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('appointment/', views.appointment_view, name='appointment'),
    path('contact/', views.contact_view, name='contact'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('enquiries/', views.list_enquiries, name='list_enquiries'),
    path('enquiries/edit/<int:id>/', views.edit_enquiry, name='edit_enquiry'),
    path('enquiries/delete/<int:id>/', views.delete_enquiry, name='delete_enquiry'),
    path('view-enquiries/', views.view_enquiries, name='view_enquiries'),
    path('enquiries/report/', views.enquiry_report, name='enquiry_report'),
]
