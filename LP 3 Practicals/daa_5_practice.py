# Fractional Knapsack Problem using Greedy Method

class Item:
    """Class to represent an item with value and weight"""
    def __init__(self, value, weight):
        self.value = value
        self.weight = weight
        self.ratio = value / weight  # value-to-weight ratio


def fractional_knapsack(items, capacity):
    """Function to find the maximum value for the knapsack"""
    # Sort items by descending value/weight ratio
    items.sort(key=lambda x: x.ratio, reverse=True)

    total_value = 0.0  # Total value collected
    remaining_capacity = capacity

    print("\nItems sorted by value/weight ratio:")
    for item in items:
        print(f"Value: {item.value}, Weight: {item.weight}, Ratio: {item.ratio:.2f}")

    for item in items:
        if remaining_capacity == 0:
            break

        # If item can be taken completely
        if item.weight <= remaining_capacity:
            total_value += item.value
            remaining_capacity -= item.weight
            print(f"\nTaking full item: Value={item.value}, Weight={item.weight}")
        else:
            # Take the fractional part of the item
            fraction = remaining_capacity / item.weight
            total_value += item.value * fraction
            print(f"\nTaking {fraction*100:.2f}% of item: Value={item.value}, Weight={item.weight}")
            remaining_capacity = 0  # Knapsack full

    print("\nKnapsack filled successfully.")
    return total_value


# ---- MAIN EXECUTION ----
if __name__ == "__main__":
    n = int(input("Enter the number of items: "))
    items = []

    for i in range(n):
        value = float(input(f"Enter value of item {i+1}: "))
        weight = float(input(f"Enter weight of item {i+1}: "))
        items.append(Item(value, weight))

    capacity = float(input("\nEnter the capacity of knapsack: "))

    max_value = fractional_knapsack(items, capacity)
    print(f"\nMaximum value obtained = {max_value:.2f}")
