from django.shortcuts import render, redirect
from django.http import HttpResponse
from medicio.models import enquiry_table, Appointment
# from .models import enquiry_table, Appointment
from django.utils import timezone
from datetime import datetime
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# INDEX VIEW
def index(request):
    if request.user.is_staff:
        return redirect('login')
    return render(request, 'index.html')


# CONTACT FORM VIEW
def contact_view(request):
    if request.method == "POST":
        a = request.POST.get('name')
        b = request.POST.get('email')
        c = request.POST.get('subject')
        d = request.POST.get('message')
        enquiry = enquiry_table(name=a, email=b, subject=c, message=d)
        enquiry.save()

        messages.success(request, 'Enquiry Form Submitted Successfully...')
        return redirect('index')
    
    return render(request, 'index.html')

def list_enquiries(request):
    enquiries = enquiry_table.objects.all()
    return render(request, 'list_enquiries.html', {'enquiries': enquiries})

def edit_enquiry(request, id):
    enquiry = enquiry_table.objects.get(id=id)
    if request.method == 'POST':
        enquiry.name = request.POST.get('name')
        enquiry.email = request.POST.get('email')
        enquiry.subject = request.POST.get('subject')
        enquiry.message = request.POST.get('message')
        enquiry.save()
        messages.success(request, 'Enquiry updated successfully!')
        return redirect('list_enquiries')
    return render(request, 'edit_enquiry.html', {'enquiry': enquiry})

def delete_enquiry(request, id):
    enquiry = enquiry_table.objects.get(id=id)
    enquiry.delete()
    messages.success(request, 'Enquiry deleted successfully!')
    return redirect('list_enquiries')


# APPOINTMENT FORM VIEW
def appointment_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        appointment_date = request.POST.get('appointment_date')
        department = request.POST.get('department')
        doctor = request.POST.get('doctor')
        message = request.POST.get('message')

        appointment = Appointment(
            name=name,
            email=email,
            phone=phone,
            appointment_date=appointment_date,
            department=department,
            doctor=doctor,
            message=message
        )
        appointment.save()

        messages.success(request, "Appointment request submitted successfully.")
        return redirect(index)   # make sure you have path('', views.index, name='home')

    # ✅ for GET request → show appointment form/page
    return render(request, 'appointment.html')



# LOGIN VIEW
def login_user(request):
    if request.method == "POST":
        a = request.POST['username']
        b = request.POST['password']
        
        user = authenticate(request, username=a, password=b)

        if user is not None:
            login(request, user)
            request.session['username'] = a
            return redirect('dashboard')
        else:
            messages.error(request, 'Incorrect username or password!')
    
    return render(request, 'login.html')


# DASHBOARD VIEW
@login_required(login_url='login')
def dashboard(request):
    username = request.session.get('username')
    appointments = Appointment.objects.all()
    enquiries = enquiry_table.objects.all()
    return render(request, 'dashboard/index.html', {
        'username': username,
        'appointments': appointments,
        'enquiries': enquiries
    })


# LOGOUT VIEW
def logout_user(request):
    logout(request)
    return redirect('login')


def view_enquiries(request):
    enquiries = enquiry_table.objects.all().order_by('-date')  # optional: newest first
    return render(request, 'view_enquiries.html', {'enquiries': enquiries})

def enquiry_report(request):
    enquiries = enquiry_table.objects.all()
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    if start_date and end_date:
        enquiries = enquiries.filter(date__range=[start_date, end_date])

    context = {
        'enquiries': enquiries,
        'start_date': start_date,
        'end_date': end_date,
    }
    return render(request, 'enquiry_report.html', context)

