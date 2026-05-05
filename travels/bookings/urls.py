
from django.urls import path
from .views import Registerview,loginview,BusListCreateView,UserBookingView,BookingView
urlpatterns = [
    path('buses/',BusListCreateView.as_view(),name='buslist'),
    path('register/',Registerview.as_view(),name = 'register'),
    path('login/',loginview.as_view(),name= 'login'),
    path('user/<int:user_id>/bookings/',UserBookingView.as_view(),name = 'user_bookings'),
    path('bookings/',BookingView.as_view(),name = 'bookings')
]
