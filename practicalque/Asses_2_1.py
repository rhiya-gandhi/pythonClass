# Q1. Create Room class with:
# • Room Number
# • Room Type (5)
# Q2. Create object and display room details (5)

from datetime import date 
import hotel_utils
import threading
import time 

# Q8. Create hotelutils.py module and import it (5)
class Room:
    def __init__(self,roomNo,roomty,charge):
        self.roomNo = roomNo
        self.roomty= roomty
        self.__charge = charge
        self.Booking_date = date.today()

    def display(self):
        print("room number: ",self.roomNo)
        print("room type: ",self.roomty)
        print("room charge: ",self.get_charge())
        print("booking date: ",self.Booking_date)
        # Q7. Store Booking Date using datetime module (5)
  # Q3. Implement Getter and Setter for Room Charge (5)      
    def get_charge(self):
        return self.__charge 
    
    def set_charge(self,new_charge):
        self.__charge = new_charge
        print("new price of room: ", self.get_charge())
# Q4. Calculate Total Bill using methods (5)
    def tot_bill(self):
        try:
            days = int(input("enter how may day do u want room: "))
            if days < 0:
                raise ValueError("invalid days")
            bill = self.get_charge() * days
            discount = hotel_utils.calculate_dis(bill)
            final_bill = bill - discount
            print("your final bill will be: ", final_bill)
        
        except ValueError as e :
            print(e)

    def __add__(self,other):
        return self.__charge + other.__charge
def reserve_room():
    print("customer reserving")
    time.sleep(2)
    print("reservation done")

# Q5. Create Hotel container class to store reservations (5)
class Hotel():
    def __init__(self):
        self.Rooms = []

    def add_room(self,Room):
        self.Rooms.append(Room)

    def display_room(self):
        for r in self.Rooms:
            r.display()


r1 = Room(1,"AC",1000)
r2 = Room(2,"Non-AC",500)
r1.display()
r2.display()
r2.set_charge(800)
r2.tot_bill()
# Q9. Implement Operator Overloading (+) for combining room charges (5)
print(r1+r2)

h1 = Hotel()
h1.add_room(r1)
h1.add_room(r2)
h1.display_room()
t1 = threading.Thread(target=reserve_room)
t2 = threading.Thread(target=reserve_room)
t1.start()
t2.start()
t1.join()
t2.join()
print("all booking done")

# Q10. Implement multithreading for simultaneous room reservations (5)

