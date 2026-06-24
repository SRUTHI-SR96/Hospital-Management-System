from.import views
from django.urls import path

urlpatterns = [
    path('',views.index),
    path('Booking/',views.Booking_view),
    path('doctors/',views.doctors),
    path('departments/',views.departments),
    path('departments/<int:dept_id>/doctors/', views.department_doctors),
    path('login/',views.login_page),
    path('logout/',views.logout_page),
    path('view-bookings/', views.view_bookings),
]