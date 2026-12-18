# Test Cases - Grocery Shop System

| ID | Scenario | Input | Expected Result | Status |
|----|----------|-------|-----------------|--------|
| TC01 | Add valid product | Code: P101, Name: Milk, Qty: 20, Cat: Drinks | Product added successfully! | Pass |
| TC02 | Duplicate code | Code: P101 (again) | Rejected: Product code already exists. | Pass |
| TC03 | Search valid code | Enter code: P101 | Milk \| Quantity: 20 \| Drinks | Pass |
| TC04 | Search invalid code | Enter code: P999 | Product not found. | Pass |
| TC05 | Negative stock | Quantity: -5 | Error: Quantity cannot be negative. | Pass |
| TC06 | Non-numeric stock | Quantity: "abc" | Error: Quantity must be an integer. | Pass |
| TC07 | Add valid order | Code: P101, Qty: 3 | Order added to queue. | Pass |
| TC08 | Process order | (Select Option 5) | Processed: P101, 3 units. Stock: 17. | Pass |
| TC09 | Insufficient stock | Order Qty: 50 (Stock: 17) | Insufficient stock. | Pass |
| TC10 | Empty queue | (Select Option 5 with no orders) | No pending orders. | Pass |
| TC11 | Back with 0/1 entry | (History size < 2) | No previous product in history. | Pass |
| TC12 | Search 2 products then Back | Search P101, P102, then Back | After Back: P101 - Milk | Pass |
| TC13 | Display Linked List | (Select Option 9) | HEAD -> Milk -> Rice -> None | Pass |
| TC14 | Display Categories | (Select Option 10) | Grocery \n  Drinks \n    Milk | Pass |
| TC15 | Performance Test | (Select Option 11) | Timings for 100, 1000, 10000 records shown. | Pass |
| TC16 | Invalid menu choice | Selection: 99 | Invalid choice. Please try again. | Pass |
