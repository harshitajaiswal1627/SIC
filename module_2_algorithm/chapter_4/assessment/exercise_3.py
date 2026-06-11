from collections import deque

class RailwayReservationSystem:
    def __init__(self):
        self.queue = deque()

    # 1. Add Passenger
    def add_passenger(self, name):
        self.queue.append(name)
        print(f"Passenger Added: {name}")

    # 2. Serve Passenger
    def serve_passenger(self):
        if self.queue:
            served = self.queue.popleft()
            print(f"Passenger Served:\n{served}")
        else:
            print("No passengers in the queue.")

    # 3. View Next Passenger
    def view_next_passenger(self):
        if self.queue:
            print(f"Next Passenger:\n{self.queue[0]}")
        else:
            print("No passengers waiting.")

    # 4. Display Waiting Queue
    def display_queue(self):
        if self.queue:
            print("Passengers Waiting:\n")
            for passenger in self.queue:
                print(passenger)
        else:
            print("No passengers in the queue.")


# --- Example Usage ---
system = RailwayReservationSystem()

# Input: Add Passenger
system.add_passenger("Ravi")
system.add_passenger("Priya")
system.add_passenger("Arjun")

print("\nCurrent Queue:\n")
system.display_queue()

# Input: View Next Passenger
print("\n")
system.view_next_passenger()

# Input: Serve Passenger
print("\n")
system.serve_passenger()

# Input: Display Queue
print("\n")
system.display_queue()