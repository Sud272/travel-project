from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Bus(models.Model):

#Create table
#Store data
#Allow queries  ah models.model pedthe ivanni chesthay
    bus_name = models.CharField(max_length=100)
    number = models.CharField(max_length=20, unique=True)
    origin = models.CharField(max_length=50)
    destination = models.CharField(max_length=50)
    features = models.TextField()
    start_time = models.TimeField()
    reach_time = models.TimeField()
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
     return f"{self.bus_name} {self.number} {self.origin} {self.destination} "
#Text → CharField | Big text → TextField | Number → IntegerField | Money → DecimalField | Time → TimeField

class Seat(models.Model):
    bus = models.ForeignKey('Bus',on_delete=models.CASCADE,related_name='seats')
    seat_number = models.CharField(max_length=10)
    is_booked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.bus} {self.seat_number} "   
    #ivi vachi manam output page lo manaki ivi bayataki kanapinvhali ante ila chey

class Bookings(models.Model): #you are creating a db table called bookings amd store booking details
       user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='bookings')
       bus = models.ForeignKey(Bus,on_delete=models.CASCADE,related_name='bookings')
       seat = models.ForeignKey(Seat,on_delete=models.CASCADE,related_name='bookings')
       booking_time = models.DateTimeField(auto_now_add=True)
#Booking is linked to one bus
#Booking is linked to one seat
#Every booking must belong to a userand bus,seat
       def __str__(self):
          return f"{self.user.username} {self.bus.bus_name} {self.bus.start_time} {self.bus.reach_time} {self.seat.seat_number}"