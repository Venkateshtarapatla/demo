import datetime

class Hotel:
    def __init__(self):
        self.customer_details = {}
        self.room_rent = 0
        self.food_bill = 0
        self.laundry_bill = 0
        self.game_bill = 0
        self.additional_charges = 50  # fixed service charge
        self.room_number = 101

    def input_customer_data(self):
        print("\n--- Enter Customer Details ---")
        self.customer_details['name'] = input("Enter your name: ")
        self.customer_details['address'] = input("Enter your address: ")
        self.customer_details['check_in'] = input("Enter check-in date (dd/mm/yyyy): ")
        self.customer_details['check_out'] = input("Enter check-out date (dd/mm/yyyy): ")
        print("Customer data recorded successfully.")

    def calculate_room_rent(self):
        print("\n--- Room Rent ---")
        print("1. Single Room - ₹1000/night")
        print("2. Double Room - ₹2000/night")
        print("3. Deluxe Room - ₹3000/night")
        print("4. Suite - ₹5000/night")
        choice = int(input("Choose room type (1-4): "))
        nights = int(input("Enter number of nights: "))

        rates = {1: 1000, 2: 2000, 3: 3000, 4: 5000}
        if choice in rates:
            self.room_rent = rates[choice] * nights
            print(f"Room rent for {nights} night(s): ₹{self.room_rent}")
        else:
            print("Invalid room type selected.")

    def calculate_food_bill(self):
        print("\n--- Restaurant Menu ---")
        menu = {
            1: ('Pasta', 250),
            2: ('Pizza', 300),
            3: ('Burger', 150),
            4: ('Coffee', 100),
            5: ('Exit', 0)
        }

        while True:
            for key, item in menu.items():
                print(f"{key}. {item[0]} - ₹{item[1]}")
            choice = int(input("Select food item number (5 to exit): "))
            if choice == 5:
                break
            quantity = int(input("Enter quantity: "))
            if choice in menu:
                self.food_bill += menu[choice][1] * quantity
        print(f"Total Restaurant Bill: ₹{self.food_bill}")

    def calculate_laundry_bill(self):
        print("\n--- Laundry Service ---")
        items = {
            1: ('Shirt', 30),
            2: ('Trousers', 40),
            3: ('Saree', 50),
            4: ('Exit', 0)
        }

        while True:
            for key, item in items.items():
                print(f"{key}. {item[0]} - ₹{item[1]}")
            choice = int(input("Select item (4 to exit): "))
            if choice == 4:
                break
            quantity = int(input("Enter quantity: "))
            if choice in items:
                self.laundry_bill += items[choice][1] * quantity
        print(f"Total Laundry Bill: ₹{self.laundry_bill}")

    def calculate_game_bill(self):
        print("\n--- Game Zone ---")
        games = {
            1: ('Bowling', 100),
            2: ('Video Games', 150),
            3: ('VR Experience', 200),
            4: ('Exit', 0)
        }

        while True:
            for key, game in games.items():
                print(f"{key}. {game[0]} - ₹{game[1]} per hour")
            choice = int(input("Select game (4 to exit): "))
            if choice == 4:
                break
            hours = int(input("Enter hours played: "))
            if choice in games:
                self.game_bill += games[choice][1] * hours
        print(f"Total Game Bill: ₹{self.game_bill}")

    def display_final_bill(self):
        print("\n=== Final Bill ===")
        print(f"Customer Name: {self.customer_details.get('name', 'N/A')}")
        print(f"Address: {self.customer_details.get('address', 'N/A')}")
        print(f"Check-in: {self.customer_details.get('check_in', 'N/A')}")
        print(f"Check-out: {self.customer_details.get('check_out', 'N/A')}")
        print(f"Room Number: {self.room_number}")
        print(f"Room Rent: ₹{self.room_rent}")
        print(f"Restaurant Bill: ₹{self.food_bill}")
        print(f"Laundry Bill: ₹{self.laundry_bill}")
        print(f"Game Charges: ₹{self.game_bill}")
        print(f"Additional Service Charges: ₹{self.additional_charges}")
        total = self.room_rent + self.food_bill + self.laundry_bill + self.game_bill + self.additional_charges
        print(f"Total Amount: ₹{total}")
        print("Thank you for staying with us!")

# Main Function
def main():
    hotel = Hotel()

    while True:
        print("\n------ Hotel Management System ------")
        print("1. Enter Customer Details")
        print("2. Calculate Room Rent")
        print("3. Restaurant Bill")
        print("4. Laundry Bill")
        print("5. Game Bill")
        print("6. Show Final Bill")
        print("7. Exit")
        choice = int(input("Choose an option: "))

        if choice == 1:
            hotel.input_customer_data()
        elif choice == 2:
            hotel.calculate_room_rent()
        elif choice == 3:
            hotel.calculate_food_bill()
        elif choice == 4:
            hotel.calculate_laundry_bill()
        elif choice == 5:
            hotel.calculate_game_bill()
        elif choice == 6:
            hotel.display_final_bill()
        elif choice == 7:
            print("Thank you! Visit Again.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
