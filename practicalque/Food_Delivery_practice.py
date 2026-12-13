# Case Study D - Food Delivery App
import asyncio
import random


# Q1 - Restaurant class with constructor
class Restaurant:
    def __init__(self, name, prep_time, rating):
        self.name = name
        self.prep_time = prep_time
        self.__rating = 0
        self.set_rating(rating)

    # Q3 - Getter
    def get_rating(self):
        return self.__rating

    # Q3 - Setter (Q6 - raises error)
    def set_rating(self, rating):
        if rating < 1 or rating > 5:
            raise ValueError("Rating must be between 1 and 5")
        self.__rating = rating

    # Q4 - Business logic
    def delivery_time(self):
        return self.prep_time + 2

    # Q9 - Operator overloading
    def __gt__(self, other):                              # r1 > r2 compares ratings
        return self.get_rating() > other.get_rating()

    # Q2 - Display
    def display(self):
        print(f"{self.name} | Rating: {self.get_rating()} | Delivery: {self.delivery_time()}s")


# Q8 - Inheritance and overriding
class CloudKitchen(Restaurant):
    def delivery_time(self):                              # overridden
        return self.prep_time                             # no +2, faster


# Q5 - Container class
class FoodApp:
    def __init__(self, name):
        self.name = name
        self.restaurants = []

    def add_restaurant(self, rest):
        self.restaurants.append(rest)

    def best_rated(self):
        best = self.restaurants[0]
        for r in self.restaurants:
            if r > best:                                  # uses our overloaded >
                best = r
        return best

    def show_all(self):
        print(f"\n--- {self.name} ---")
        for r in self.restaurants:
            r.display()


# Q10 - asyncio: order from all restaurants at once
async def order_from(rest):
    order_id = random.randint(1000, 9999)                 # Q7 - random
    t = rest.delivery_time()
    print(f"Order #{order_id} placed at {rest.name}")
    await asyncio.sleep(t)
    print(f"Food from {rest.name} arrived ({t}s)")


async def order_all(app):
    await asyncio.gather(*[order_from(r) for r in app.restaurants])
    print("All food arrived")


# ---------------- Main Program ----------------
app = FoodApp("PuneEats")
r1 = Restaurant("Vaishali", 1, 4)                         # 3s
r2 = Restaurant("Goodluck Cafe", 2, 5)                    # 4s
r3 = CloudKitchen("Box8", 1, 3)                           # 1s
app.add_restaurant(r1)
app.add_restaurant(r2)
app.add_restaurant(r3)

# Q6 - Exception handling
try:
    Restaurant("Test", 1, 7)
except ValueError as e:
    print("Error:", e)

app.show_all()
print("\nVaishali > Box8 ?", r1 > r3)                    # Q9
print("Best rated:", app.best_rated().name)

print("\nOrdering from all restaurants...")
asyncio.run(order_all(app))