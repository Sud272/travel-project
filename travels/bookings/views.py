#authicate,permission,token,status,response,generics,apiviews

from django.contrib.auth import authenticate  #Import a function to check username & password
from rest_framework.permissions import IsAuthenticated  #Import a permission to allow only logged-in users
from rest_framework.authtoken.models import Token #Import Token model to create login keY
from rest_framework import status,generics 
from rest_framework.views import APIView #everything maname rayali example user wants to see all buses wt you are doing is ;u written all step by step own get all buses,loop thgropugh each buses ala ... 
#👉 status → used to send response codes (success/error)
#👉 generics → used to create APIs quickly with less code
from rest_framework.response import Response
from .serializers import UserRegisterSerializer,BusSerializer, BookingSerializer
from .models import Bus ,Seat ,Bookings


class Registerview(APIView):
    def post(self,request):
        serializer = UserRegisterSerializer(data= request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, created = Token.objects.get_or_create(user = user)
            return Response({'token':token.key},status = status.HTTP_201_CREATED)
        return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)
    
class loginview(APIView):
     def post(self,request):
         username = request.data.get('username')
         password = request.data.get('password')
         user = authenticate(username = username,password = password)

         if user:
            token, created = Token.objects.get_or_create(user = user)
            return Response({'token':token.key,'user_id':user.id},status = status.HTTP_201_CREATED) 
    #👉 token.key = ticket code
    #👉 user.id = passenger ID
class BusListCreateView(generics.ListCreateAPIView):#You open app → search buses → list appears
    queryset = Bus.objects.all()  #Take all buses from bus database and use them here”
    serializer_class=BusSerializer  #bus serilizer ki velli Take Bus data and convert it into simple format”

class BusDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Bus.objects.all()
    serializer_class=BusSerializer 

class BookingView(APIView): #Only logged-in users can book tickets
    permission_classes = [IsAuthenticated]

    def post (self,request):# Runs when user clicks “Book Now
        seat_id = request.data.get('seat') #Get which seat user selected
        try:
            seat = Seat.objects.get(id=seat_id) #Go to database and find that seat
            if seat.is_booked:
                return Response({'error':'seat already booked'},status = status.HTTP_400_BAD_REQUEST)
            
            seat.is_booked = True #Mark seat as booked
            seat.save()

            bookings = Bookings.objects.create(   #Create ticket meansTo create a new booking (ticket) in database
                user = request.user,
                bus = seat.bus,
                seat = seat
            )
            serializer = BookingSerializer(bookings)   #control goes to bookingserializer
            return Response(serializer.data,status = status.HTTP_201_CREATED)

        except Seat.DoesNotExist:
            return Response({'error':'invalid seat id'},status= status.HTTP_400_BAD_REQUEST)


class UserBookingView(APIView):#why this means Because a user can have multiple bookings (tickets
    permission_classes = [IsAuthenticated]  #Only logged-in users can access

    def get(self,request,user_id): #Runs when user wants to see bookings
        if request.user.id !=user_id:
            return Response({'error':'unauthorized'},status = status.HTTP_401_UNAUTHORIZED)
        
        bookings = Bookings.objects.filter(user_id = user_id)  
        serializer = BookingSerializer(bookings,many=True)  #convert multiple bookings into JSON becoz Because user has multiple tickets
        return Response(serializer.data)  #Send all bookings to app
#[
 # {"bus": "Orange Travels", "seat": 5},
 # {"bus": "VRL Travels", "seat": 2}
#] 









    