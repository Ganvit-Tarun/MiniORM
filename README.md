# Pure Python ORM

A lightweight, dependency-free Object-Relational Mapper (ORM) built from scratch in pure Python using Metaclasses and the Descriptor protocol.

## 📖 Overview
This project demonstrates how to build a fully functional ORM without relying on heavy external libraries like SQLAlchemy or Hibernate. It bridges the gap between object-oriented programming and relational database architecture by utilizing advanced Python concepts like **metaprogramming** and **runtime introspection**. 

## ✨ Key Features
* **Auto-DDL:** Automatically generates `CREATE TABLE` SQLite statements based on your Python class definitions.
* **Metaclass Introspection:** Intercepts class creation at runtime to dynamically map Python attributes to database columns.
* **Descriptor Protocol Validation:** Uses base classes for robust field mapping and validation (e.g., `StringField`, `IntField`).
* **Full CRUD Functionality:** Seamlessly Create, Read, Update, and Delete database records using Python objects.
* **SQL Injection Protection:** Dynamically constructs parameterized SQL queries safely.

## 📂 Project Structure
* `fields.py`: Contains the classes (`StringField`, `IntField`) that manage data types and schema definitions.
* `model.py`: The core engine containing the `ModelMetaclass` and base `Model`. It handles the SQLite database connections, SQL generation, and data hydration.
* `example.py`: The implementation script demonstrating how to define models and execute database operations.

## 🚀 Quick Start

### 1. Define Your Model
```python
from model import Model
from fields import StringField, IntField

class Product(Model):
    name = StringField()
    price = IntField()
    stock = IntField()
