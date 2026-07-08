
from model import Model
from fields import StringField, IntField
# 1. Re-define the Product class so it picks up the updated base Model
class Product(Model):
    name = StringField()
    price = IntField()
    stock = IntField()

# 2. Create the physical database table (like Hibernate's auto-DDL)
Product.create_table()

# 3. Create a Python object
laptop = Product(name="MacBook Pro", price=2000, stock=15)
mouse = Product(name="Logitech MX Master", price=100, stock=40)

# 4. Save them to the actual SQLite database file
laptop.save()
mouse.save()
inventory = Product.get_all()

# Loop through the Python objects and print their attributes
for item in inventory:
    print(f"Product: {item.name} | Price: ${item.price} | Stock: {item.stock}")
# Test 1: Filter by a single condition
expensive_items = Product.filter(price=2000)
for item in expensive_items:
    print(f"Found expensive item: {item.name}")

# Test 2: Filter by multiple conditions (AND)
specific_items = Product.filter(name="Logitech MX Master", stock=40)
for item in specific_items:
    print(f"Found specific item: {item.name} with {item.stock} in stock.")
macbooks = Product.filter(name="MacBook Pro")
my_laptop = macbooks[0]

# 2. UPDATE: Change the price and stock
my_laptop.update(price=2200, stock=10)

# Verify the Python object updated in memory
print(f"New Price: {my_laptop.price}")

# 3. DELETE: Remove the item entirely
my_laptop.delete()

# Verify it is gone from the database
remaining = Product.filter(name="MacBook Pro")
print(f"MacBooks remaining in DB: {len(remaining)}")    