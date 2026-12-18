import time
from collections import deque

# Step 1: Initialize Data Structures
products = {}           # Dictionary: code -> {name, quantity, category}
product_codes = set()   # Set: stores unique product codes
orders = deque()        # Queue: stores (code, quantity)
history = []            # Stack: stores product codes of successful searches
categories = {"Grocery": {}} # Tree-like nested dictionary

# Step 11: Singly Linked List Implementation
class Node:
    def __init__(self, code):
        self.code = code
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, code):
        new_node = Node(code)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def display(self, products_dict):
        current = self.head
        output = "HEAD -> "
        while current:
            name = products_dict.get(current.code, {}).get('name', 'Unknown')
            output += f"{name} -> "
            current = current.next
        output += "None"
        print(output)

# Step 3: Add product
def add_product():
    code = input("Code: ").strip()
    if not code:
        print("Error: Code cannot be blank.")
        return
    if code in product_codes:
        print(f"Duplicate {code}: Product code already exists.")
        return

    name = input("Name: ").strip()
    if not name:
        print("Error: Name cannot be blank.")
        return

    try:
        quantity = int(input("Quantity: "))
        if quantity < 0:
            print("Error: Quantity cannot be negative.")
            return
    except ValueError:
        print("Error: Quantity must be an integer.")
        return

    category = input("Category: ").strip()
    if not category:
        print("Error: Category cannot be blank.")
        return

    # Store product
    products[code] = {
        'name': name,
        'quantity': quantity,
        'category': category
    }
    product_codes.add(code)

    # Step 12: Update Category Tree
    if category not in categories["Grocery"]:
        categories["Grocery"][category] = []
    categories["Grocery"][category].append(code)

    print("Product added successfully!")

# Step 4: Display products
def display_products():
    if not products:
        print("No products available.")
        return
    for code, info in products.items():
        print(f"{code} | {info['name']} | {info['quantity']} | {info['category']}")

# Step 5: Search product
def search_product():
    code = input("Enter code: ").strip()
    product = products.get(code)
    if product:
        print(f"{product['name']} | Quantity: {product['quantity']} | {product['category']}")
        history.append(code)
    else:
        print("Product not found.")

# Step 6: Add order
def add_order():
    code = input("Enter product code: ").strip()
    if code not in products:
        print("Error: Unknown product code.")
        return

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Error: Quantity must be a positive integer.")
            return

        # Check current stock (teaching version rule)
        if quantity > products[code]['quantity']:
            print(f"Insufficient stock. Available: {products[code]['quantity']}")
            return

        orders.append({'code': code, 'quantity': quantity})
        print(f"Order added to queue: {code}, {quantity} units")
    except ValueError:
        print("Error: Quantity must be an integer.")

# Step 7: Process order
def process_order():
    if not orders:
        print("No pending orders.")
        return

    order = orders.popleft()
    code = order['code']
    order_qty = order['quantity']

    # Recheck stock
    product = products.get(code)
    if product and product['quantity'] >= order_qty:
        product['quantity'] -= order_qty
        print(f"Processed: {code} - {product['name']}, {order_qty} units")
        print(f"Remaining stock: {product['quantity']}")
    else:
        print(f"Order for {code} could not be fulfilled (Insufficient stock).")

    print(f"Pending orders: {len(orders)}")

# Step 8: View orders
def view_orders():
    if not orders:
        print("No orders pending.")
        return
    print("Pending Orders (Oldest First):")
    for i, order in enumerate(orders, 1):
        print(f"Order {i}: {order['code']}, {order['quantity']} units")

# Step 9: View history
def view_history():
    if not history:
        print("Search history is empty.")
        return
    print("Search History (Newest to Oldest):")
    for code in reversed(history):
        name = products.get(code, {}).get('name', 'Unknown')
        print(f"{code} - {name}")

# Step 10: Go back
def previous_product():
    if len(history) < 2:
        print("No previous product in history.")
        return

    # Pop the latest entry
    history.pop()
    # Read the new top entry
    prev_code = history[-1]
    product = products.get(prev_code)
    if product:
        print(f"After Back: {prev_code} - {product['name']}")
    else:
        print("Previous product details not found.")

# Step 11: Display Linked List
def display_linked_list():
    ll = LinkedList()
    for code in products:
        ll.append(code)
    ll.display(products)

# Step 12: Display Categories
def display_categories():
    print("Grocery")
    for cat, codes in categories["Grocery"].items():
        print(f"  {cat}")
        for code in codes:
            name = products.get(code, {}).get('name', 'Unknown')
            print(f"    {name}")

# Step 13: Performance Test
def performance_test():
    print("Running Performance Test...")
    sizes = [100, 1000, 10000]
    for size in sizes:
        test_products = {f"P{i:05}": f"Product {i}" for i in range(size)}
        target_code = f"P{size-1:05}"

        # Dictionary Lookup
        start = time.perf_counter()
        for _ in range(1000):
            _ = test_products.get(target_code)
        dict_time = (time.perf_counter() - start) / 1000

        # Linear Search
        test_list = list(test_products.items())
        start = time.perf_counter()
        for _ in range(1000):
            for code, name in test_list:
                if code == target_code:
                    break
        linear_time = (time.perf_counter() - start) / 1000

        print(f"Records: {size}")
        print(f"Target: {target_code}")
        print(f"Dictionary average: {dict_time:.10f} seconds")
        print(f"Linear search average: {linear_time:.10f} seconds")
        print("-" * 30)

def main():
    print("Grocery Shop System Started Successfully")
    while True:
        print("\n--- Main Menu ---")
        print("1. Add Product       7. View Search History")
        print("2. Display Products  8. Previous Product")
        print("3. Search Product    9. Display Linked List")
        print("4. Add Order        10. Display Categories")
        print("5. Process Order    11. Performance Test")
        print("6. Pending Orders   12. Exit")

        choice = input("Select an option: ").strip()

        if choice == '1':
            add_product()
        elif choice == '2':
            display_products()
        elif choice == '3':
            search_product()
        elif choice == '4':
            add_order()
        elif choice == '5':
            process_order()
        elif choice == '6':
            view_orders()
        elif choice == '7':
            view_history()
        elif choice == '8':
            previous_product()
        elif choice == '9':
            display_linked_list()
        elif choice == '10':
            display_categories()
        elif choice == '11':
            performance_test()
        elif choice == '12':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
