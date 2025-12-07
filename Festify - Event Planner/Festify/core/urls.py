# core/urls.py

from django.urls import path
from . import views
from .views import my_bookings_view, dashboard_view

urlpatterns = [
    path('', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('booking/', views.booking_view, name='booking'),
    path('logout/', views.logout_view, name='logout'),
    path('my-bookings/', my_bookings_view, name='my_bookings'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('my-bookings/', views.my_bookings_view, name='my_bookings'),
    path('complete-booking/<int:booking_id>/', views.complete_booking_view, name='complete_booking'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking_view, name='cancel_booking'),
]

