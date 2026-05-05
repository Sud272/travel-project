from django.db.models.signals import post_save  #“after saving Bus → automatically do something Because seats should be created only after the bus exists in database
from django.dispatch import receiver         #When a new bus is added 🚍 many actions are possible, so Django can’t guess what to do—you must specify it.  means seats orassign driver e function cheyalo clear ga cheppali

from .models import Bus,Seat

@receiver(post_save,sender= Bus)   #This tells Django: after saving a Bus, run this specific function.
def create_seats_for_bus(sender,instance, created,**kwargs): #Django calls it automatically when Bus is saved
    if created:
        for i in range(1,instance.no_of_seats +1):
            Seat.objects.create(bus=instance,seat_number = f"s{i}")

#Seat.objects.create(...)=Create a new Seat in database
#instance = bus  means “Attach this seat to that Bus'
#👉 "S" + number = seat_name  text and number kalipi rayachu ila f string vesi  lekunte seat_number = "S" + str(i) ilan python ga rayali