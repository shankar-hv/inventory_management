"""
Python Basics Challenge

Your task is to create a simple inventory management system for a small shop.
The program should allow the user to perform the following actions:

1. View the current inventory.
2. Add a new item to the inventory.
3. Update the quantity of an existing item.
4. Search for an item by name.
5. Exit the program.

The inventory will be stored as a dictionary, where the key is the item name
(a string) and the value is the item's quantity (an integer).
The program should run continuously until the user chooses to exit.

Requirements:
- Use variables and different data types (strings, integers, floats).
- Use a dictionary to store the inventory.
- Use a `while` loop to keep the program running.
- Use an `if/elif/else` block to handle the user's menu choice.
- Define and use functions for each action (view, add, update, search).
- Use the `input()` function to get user input and `print()` for output.
- Implement basic error handling using `try-except` blocks (e.g., to handle invalid number input).
- Use a `for` loop to iterate and display the inventory.
- Include comments to explain your code.

Good luck!
"""

# -------------------- Start of your code below this line --------------------

# Global inventory dictionary
inventory = {
    "apples": 50,
    "bananas": 75,
    "oranges": 100
}


def view_inventory():
    """Prints the current inventory."""
    print("\n--- Current Inventory ---")
    if not inventory:
        print("The inventory is empty.")
    else:
        # Loop through the dictionary and print each item and its quantity
        for item, quantity in inventory.items():
            print(f"- {item.capitalize()}: {quantity}")
    print("-------------------------")


def add_item():
    """Adds a new item to the inventory."""
    item_name = input("Enter the name of the new item: ").lower()
    if item_name in inventory:
        print(f"'{item_name}' already exists. Use the 'update' option to change its quantity.")
        return

    try:
        # Using a while loop for robust input validation
        while True:
            quantity_str = input(f"Enter the quantity for {item_name}: ")
            quantity = int(quantity_str)
            if quantity >= 0:
                inventory[item_name] = quantity
                print(f"'{item_name}' added to inventory with quantity {quantity}.")
                break
            else:
                print("Quantity cannot be negative. Please enter a valid number.")
    except ValueError:
        print("Invalid input. Please enter a number for the quantity.")


def update_item_quantity():
    """Updates the quantity of an existing item."""
    item_name = input("Enter the name of the item to update: ").lower()
    if item_name not in inventory:
        print(f"Error: '{item_name}' not found in inventory.")
        return

    try:
        new_quantity_str = input(f"Enter the new quantity for '{item_name}': ")
        new_quantity = int(new_quantity_str)
        if new_quantity >= 0:
            inventory[item_name] = new_quantity
            print(f"Quantity of '{item_name}' updated to {new_quantity}.")
        else:
            print("Quantity cannot be negative. Please enter a valid number.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def search_item():
    """Searches for an item in the inventory and displays its quantity."""
    item_name = input("Enter the name of the item to search for: ").lower()
    if item_name in inventory:
        quantity = inventory[item_name]
        print(f"\nItem found! {item_name.capitalize()} has a quantity of {quantity}.")
    else:
        print(f"'{item_name}' was not found in the inventory.")


def display_menu():
    """Displays the main menu to the user."""
    print("\n\n--- Inventory Management System ---")
    print("1. View Inventory")
    print("2. Add New Item")
    print("3. Update Item Quantity")
    print("4. Search for Item")
    print("5. Exit")
    print("-----------------------------------")


def main():
    """Main function to run the inventory program."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            view_inventory()
        elif choice == '2':
            add_item()
        elif choice == '3':
            update_item_quantity()
        elif choice == '4':
            search_item()
        elif choice == '5':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


# Run the main program
if __name__ == "__main__":
    main()
