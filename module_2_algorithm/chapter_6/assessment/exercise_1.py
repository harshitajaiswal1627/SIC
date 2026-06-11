# ATM Cash Dispensing System using Greedy Algorithm

def atm_cash_dispense(amount):
    # Available denominations
    denominations = [500, 200, 100, 50, 20]
    notes_count = {}
    total_notes = 0

    print("ATM Cash Dispensing Summary")
    print(f"Withdrawal Amount: ₹{amount}")
    print("Denomination Breakdown:")

    for note in denominations:
        if amount >= note:
            count = amount // note
            notes_count[note] = count
            amount -= count * note
            total_notes += count
            print(f"₹{note} × {count} = ₹{note * count}")

    print(f"\nTotal Notes Dispensed = {total_notes}")


# Main program
if __name__ == "__main__":
    withdrawal_amount = int(input("Enter withdrawal amount (multiple of 10): "))
    atm_cash_dispense(withdrawal_amount)
