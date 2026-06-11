def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[0]
        left = [x for x in arr[1:] if x <= pivot]
        right = [x for x in arr[1:] if x > pivot]
        return quick_sort(left) + [pivot] + quick_sort(right)


# Main program
n = int(input("Enter number of ticket prices: "))
prices = []

print("Enter ticket prices:")
for _ in range(n):
    prices.append(int(input()))

print("\nOriginal Ticket Prices:")
print(" ".join(map(str, prices)))

sorted_prices = quick_sort(prices)

print("\nSorted Ticket Prices:")
for p in sorted_prices:
    print(p)

cheapest = sorted_prices[0]
costliest = sorted_prices[-1]

print(f"\nCheapest Ticket: {cheapest}")
print(f"Costliest Ticket: {costliest}")
