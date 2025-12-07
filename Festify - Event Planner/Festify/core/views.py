from django.shortcuts import render,redirect
from .forms import BookingForm
from django.contrib import messages
from .models import UserProfile, AdminProfile
from django.contrib.auth.hashers import make_password,check_password
 
# Create your views here.

def home_view(request):
    return render(request, 'core/home.html')


from django.contrib.auth.hashers import make_password, check_password
from .models import UserProfile, AdminProfile
from django.shortcuts import render, redirect
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        # USER SIGNUP
        if 'full_name' in request.POST and 'confirm_password' in request.POST:
            name = request.POST['full_name']
            email = request.POST['email']
            password = request.POST['password']
            confirm = request.POST['confirm_password']

            if password != confirm:
                messages.error(request, "Passwords do not match.")
            elif UserProfile.objects.filter(email=email).exists():
                messages.error(request, "User already exists.")
            else:
                hashed_password = make_password(password)
                UserProfile.objects.create(full_name=name, email=email, password=hashed_password)
                request.session['user_email'] = email
                request.session['account_type'] = 'user'
                return redirect('home')

        # ADMIN SIGNUP
        elif 'admin_name' in request.POST and 'admin_confirm' in request.POST:
            name = request.POST['admin_name']
            email = request.POST['admin_email']
            password = request.POST['admin_pass']
            confirm = request.POST['admin_confirm']

            if password != confirm:
                messages.error(request, "Admin passwords do not match.")
            elif AdminProfile.objects.filter(email=email).exists():
                messages.error(request, "Admin already exists.")
            else:
                hashed_password = make_password(password)
                AdminProfile.objects.create(full_name=name, email=email, password=hashed_password)
                request.session['admin_email'] = email
                request.session['account_type'] = 'admin'
                return redirect('home')

        # USER LOGIN
        elif 'email' in request.POST and 'password' in request.POST:
            email = request.POST['email']
            password = request.POST['password']
            try:
                user = UserProfile.objects.get(email=email)
                if check_password(password, user.password):
                    request.session['user_email'] = user.email
                    request.session['account_type'] = 'user'
                    return redirect('home')
                else:
                    messages.error(request, "Incorrect password.")
            except UserProfile.DoesNotExist:
                messages.error(request, "User not found.")

        # ADMIN LOGIN
        elif 'admin_email' in request.POST and 'admin_password' in request.POST:
            email = request.POST['admin_email']
            password = request.POST['admin_password']
            try:
                admin = AdminProfile.objects.get(email=email)
                if check_password(password, admin.password):
                    request.session['admin_email'] = admin.email
                    request.session['account_type'] = 'admin'
                    return redirect('home')
                else:
                    messages.error(request, "Incorrect admin password.")
            except AdminProfile.DoesNotExist:
                messages.error(request, "Admin not found.")

    return render(request, 'core/login.html')


def booking_view(request):
    success = False
    if request.method == 'POST':
        form_data = BookingForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            success = True  # This flag triggers the popup
    else:
        form_data = BookingForm()
    return render(request, 'core/booking.html', {'success': success})

def logout_view(request):
    request.session.flush()
    return redirect('home')

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

def my_bookings_view(request):
    # Optional: filter bookings based on user email from session
    return render(request, 'core/my_bookings.html')

def dashboard_view(request):
    # Optional: show summary, booking count, etc.
    return render(request, 'core/dashboard.html')

from .models import Booking, UserProfile
from django.shortcuts import render

def my_bookings_view(request):
    user_email = request.session.get('user_email')

    if not user_email:
        return redirect('login')  # force login if session expired

    try:
        user = UserProfile.objects.get(email=user_email)
    except UserProfile.DoesNotExist:
        user = None

    user_bookings = Booking.objects.filter(email=user_email)

    return render(request, 'core/my_bookings.html', {
        'user': user,
        'bookings': user_bookings
    })

from .models import Booking

def dashboard_view(request):
    if request.session.get('account_type') != 'admin':
        return redirect('login')

    all_bookings = Booking.objects.all()

    return render(request, 'core/dashboard.html', {'bookings': all_bookings})

from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404

def complete_booking_view(request, booking_id):
    if request.method == 'POST':
        if request.session.get('account_type') != 'admin':
            messages.error(request, "You are not authorized to perform this action.")
            return redirect('dashboard')

        booking = get_object_or_404(Booking, id=booking_id)
        booking.delete()
        messages.success(request, "Booking marked as completed and removed.")
    
    return redirect('dashboard')

def cancel_booking_view(request, booking_id):
    if request.method == 'POST':
        booking = get_object_or_404(Booking, id=booking_id)
        if booking.email == request.session.get('user_email'):
            booking.delete()
            messages.success(request, "Booking cancelled.")
    return redirect('my_bookings')
