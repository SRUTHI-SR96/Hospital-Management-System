from django.shortcuts import render, redirect
from .models import Booking, Department, Doctors
from django.contrib.auth import authenticate, logout, login as auth_login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# 1. Home Page
def index(request):
    return render(request, 'index.html')

# 3. Booking Form View
@login_required(login_url='/login/')
def Booking_view(request):
    selected_doc_id = request.GET.get('doc_id')
    initial_data = {}
    
    if selected_doc_id:
        try:
            doctor = Doctors.objects.get(id=selected_doc_id)
            initial_data = {
                'doc_id': doctor.id,
                'doc_name': doctor.doc_name,
                'dep_name': doctor.dep_name.dep_name
            }
        except Doctors.DoesNotExist:
            pass

    if request.method == "POST":
        p_name = request.POST.get('p_name')
        p_phone = request.POST.get('p_phone')
        p_email = request.POST.get('p_email')
        doc_name = request.POST.get('doc_name')
        booking_date = request.POST.get('booking_date')

        booking_obj = Booking(
            p_name=p_name,
            p_phone=p_phone,
            p_email=p_email,
            doc_name=doc_name,
            booking_date=booking_date
        )
        booking_obj.save()
        return redirect('/')

    context = {
        'initial_data': initial_data,
        'doctors': Doctors.objects.all(),
        'departments': Department.objects.all()
    }
    return render(request, 'booking.html', context)

# 4. Our Doctors Page
@login_required(login_url='/login/')
def doctors(request):
    dict_docs = {
        'docs': Doctors.objects.all()
    }
    return render(request, 'doctors.html', dict_docs)

# 5. Departments Page
@login_required(login_url='/login/')
def departments(request):
    dict_dept = {
        'dept': Department.objects.all()
    }
    return render(request, 'department.html', dict_dept)

# 6. View Doctors by Specific Department
@login_required(login_url='/login/')
def department_doctors(request, dept_id):
    dept = Department.objects.get(id=dept_id)
    docs = Doctors.objects.filter(dep_name=dept)
    
    context = {
        'dept': dept,
        'docs': docs
    }
    return render(request, 'department_doctors.html', context)


def login_page(request):
    error = ""
    if request.method == "POST":
        u = request.POST.get('username')
        p = request.POST.get('password')

        user = authenticate(username=u, password=p)

        if user is not None:
            auth_login(request, user) 
            return redirect('/view-bookings/')
        else:
            error = "Invalid Username or password!"
            
    return render(request, 'login.html', {'error': error})

# 8. User Logout Action
def logout_page(request):
    logout(request)
    return redirect('/login/')

@login_required(login_url='/login/')
def view_bookings(request):
    all_bookings = Booking.objects.all().order_by('-booking_date')
    context = {
        'bookings': all_bookings
    }
    return render(request, 'view_bookings.html', context)
