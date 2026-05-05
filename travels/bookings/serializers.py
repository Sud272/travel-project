from rest_framework import serializers    #User requests → API takes → Django gets data → Serializer converts → API returns JSON to user ✅
from .models import Bus, Seat ,Bookings
from django.contrib.auth.models import User

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True)  # kindha nuv fields lo ichav kada so password ki idhi rayali
   #We write write_only=True so the password is accepted as input but never shown in response
    class Meta:
        model = User
        fields = ['username', 'email','password']

    def create(self, validate_date):
        user = User.objects.create_user(       #User.objects.create_user() means create a new user and store it securely in the database   artham kakunte see 9390
            username = validate_date['username'],  
            email = validate_date['email'],
            password = validate_date['password']
        )
        return user

class BusSerializer(serializers.ModelSerializer):   #(serializers.ModelSerializer) = “don’t write code yourself, use existing code”
    class Meta:   #“Take data from Bus” means meta anedhi... Meta is used to tell the serializer which model to use and which fields to include.

        model = Bus
        fields = '__all__'

class SeatSerializer(serializers.ModelSerializer):  
    class Meta:
        model = Seat
        fields = ['id', 'seat_number', 'is_booked']

class BookingSerializer(serializers.ModelSerializer):  
    bus = serializers.StringRelatedField()
    seat =  SeatSerializer()
    user =  serializers.StringRelatedField()

    class Meta:
        model = Bookings
        fields = '__all__'
        read_only_fields = ['user','booking_time','bus']

