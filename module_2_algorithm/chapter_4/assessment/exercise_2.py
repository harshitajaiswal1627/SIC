class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def display(self):
        if self.is_empty():
            print("No Parcels in Wagon")
        else:
            print("Parcels in Wagon:")
            for parcel in self.items:
                print(parcel)

    def is_empty(self):
        return len(self.items) == 0


wagon = Stack()

while True:
    print("\n--- Railway Parcel Loading System ---")
    print("1. Load Parcel")
    print("2. Unload Parcel")
    print("3. View Next Parcel")
    print("4. Display Parcels")
    print("5. Check if Wagon is Empty")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        parcel_id = input("Enter Parcel ID: ")
        wagon.push(parcel_id)
        print("Parcel Loaded Successfully")

    elif choice == 2:
        removed = wagon.pop()
        if removed:
            print("Parcel Unloaded Successfully")
            print("Removed Parcel:", removed)
        else:
            print("Error:\nNo Parcels Available For Unloading")

    elif choice == 3:
        next_parcel = wagon.peek()
        if next_parcel:
            print("Next Parcel To Be Unloaded:", next_parcel)
        else:
            print("Error:\nNo Parcels Available")

    elif choice == 4:
        wagon.display()
        if not wagon.is_empty():
            print("\nNext Parcel To Be Unloaded:", wagon.peek())

    elif choice == 5:
        if wagon.is_empty():
            print("Wagon is Empty")
        else:
            print("Wagon is Not Empty")

    elif choice == 6:
        print("Exiting System...")
        break

    else:
        print("Invalid Choice! Please try again.")
