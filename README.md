# Grocery Shop Stock and Order System

This project is a menu-driven console application built to manage product stocks, process customer orders, and track search history using various Python data structures.

## Data Structures Used
- **Dictionary / Hash Map**: Used for fast product lookup by code (O(1)).
- **Set**: Used to ensure product codes are unique.
- **Queue (collections.deque)**: Used for processing customer orders in arrival order (FIFO).
- **Stack (List)**: Used for tracking search history and "Going Back" functionality (LIFO).
- **Singly Linked List**: Used to demonstrate custom node-based traversal.
- **Nested Dictionary**: Used to represent the category tree structure.

## How to Run
1. Ensure you have Python 3 installed.
2. Navigate to the `grocery_management` directory.
3. Run the following command:
   ```bash
   python main.py
   ```

## Features
1. **Add Product**: Store code, name, quantity, and category.
2. **Display Products**: List all registered products.
3. **Search Product**: Find details by code and save to history.
4. **Order Management**: Add orders to a queue and process them one by one.
5. **History & Back**: Revisit previously searched products.
6. **Linked List**: View products as a sequence of connected nodes.
7. **Category Tree**: View products grouped by their categories.
8. **Performance Test**: Compare O(1) dictionary lookups vs O(n) linear searches.

## Performance Analysis
The performance test demonstrates the scalability of hash maps (dictionaries) compared to linear searches as the dataset grows. In a dictionary, lookup time remains nearly constant, whereas linear search time increases linearly with the number of records.
