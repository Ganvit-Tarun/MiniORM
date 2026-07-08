import sqlite3
from fields import Field
class ModelMetaclass(type):
    def __new__(mcs, name, bases, attrs):
        if name == 'Model':
            return super().__new__(mcs, name, bases, attrs)
        
        table_name = name.lower()
        mappings = {}
        for key, value in list(attrs.items()):
            if isinstance(value, Field):
                mappings[key] = value
                attrs.pop(key) 
                
        attrs['__table__'] = table_name
        attrs['__mappings__'] = mappings
        return super().__new__(mcs, name, bases, attrs)

class Model(metaclass=ModelMetaclass):
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def save(self):
        # 1. Gather the field names (columns) and their current values
        fields = []
        args = []
        for key in self.__mappings__.keys():
            fields.append(key)
            # Use getattr to get the value, defaulting to None if missing
            args.append(getattr(self, key, None))
            
        # 2. Format the SQL string components
        # Create a string of question marks for parameterized queries (e.g., "?, ?, ?")
        placeholders = ', '.join(['?'] * len(fields))
        columns = ', '.join(fields)
        
        # 3. Construct the final SQL query
        sql = f"INSERT INTO {self.__table__} ({columns}) VALUES ({placeholders});"
        
        # In a full implementation, you would pass 'sql' and 'args' to sqlite3 here.
        # For the notebook, we will just print what it generated:
        print(f"Executing SQL: {sql}")
        print(f"With parameters: {tuple(args)}")
class Model(metaclass=ModelMetaclass):
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    @classmethod
    def create_table(cls):
        """Dynamically generates and executes the CREATE TABLE statement."""
        column_defs = []
        # Loop through the mappings to pair column names with their SQL types
        for name, field in cls.__mappings__.items():
            column_defs.append(f"{name} {field.column_type}")
            
        columns_sql = ", ".join(column_defs)
        sql = f"CREATE TABLE IF NOT EXISTS {cls.__table__} ({columns_sql});"
        
        # Connect to a local SQLite file (it will be created if it doesn't exist)
        with sqlite3.connect('orm_test.db') as conn:
            conn.execute(sql)
            print(f"Executed: {sql}")

    def save(self):
        """Executes the INSERT INTO statement to save the object."""
        fields = []
        args = []
        for key in self.__mappings__.keys():
            fields.append(key)
            args.append(getattr(self, key, None))
            
        placeholders = ', '.join(['?'] * len(fields))
        columns = ', '.join(fields)
        
        sql = f"INSERT INTO {self.__table__} ({columns}) VALUES ({placeholders});"
        
        with sqlite3.connect('orm_test.db') as conn:
            # Execute the parameterized query
            conn.execute(sql, tuple(args))
            # Commit the transaction to disk
            conn.commit()
            print(f"Successfully saved to the {self.__table__} table!")
    @classmethod
    def get_all(cls):
        """Fetches all rows from the table and returns them as Python objects."""
        sql = f"SELECT * FROM {cls.__table__};"
        
        with sqlite3.connect('orm_test.db') as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            rows = cursor.fetchall()  # Returns a list of tuples, e.g., [('MacBook Pro', 2000, 15)]
            
            objects = []
            # Extract the column names in the exact order they were mapped
            field_names = list(cls.__mappings__.keys())
            
            for row in rows:
                # zip() pairs the column names with the row values: 
                # e.g., {'name': 'MacBook Pro', 'price': 2000, 'stock': 15}
                kwargs = dict(zip(field_names, row))
                
                # Instantiate a new object of the current class (cls) using the mapped dictionary
                obj = cls(**kwargs)
                objects.append(obj)
                
            return objects
    @classmethod
    def filter(cls, **kwargs):
        """Fetches rows matching the provided keyword arguments."""
        # If no filters are provided, just return everything
        if not kwargs:
            return cls.get_all()
            
        # 1. Build the WHERE clause dynamically
        conditions = []
        values = []
        for key, value in kwargs.items():
            conditions.append(f"{key} = ?")
            values.append(value)
            
        # Join multiple conditions with AND (e.g., "price = ? AND stock = ?")
        where_clause = " AND ".join(conditions)
        sql = f"SELECT * FROM {cls.__table__} WHERE {where_clause};"
        
        print(f"Executing SQL: {sql}")
        print(f"With parameters: {tuple(values)}")
        
        # 2. Execute the query and hydrate the objects
        with sqlite3.connect('orm_test.db') as conn:
            cursor = conn.cursor()
            cursor.execute(sql, tuple(values))
            rows = cursor.fetchall()
            
            objects = []
            field_names = list(cls.__mappings__.keys())
            
            for row in rows:
                obj_kwargs = dict(zip(field_names, row))
                objects.append(cls(**obj_kwargs))
                
            return objects
    def delete(self):
        """Deletes this specific object from the database."""
        conditions = []
        args = []
        # Build the WHERE clause using the object's current state
        for key in self.__mappings__.keys():
            conditions.append(f"{key} = ?")
            args.append(getattr(self, key, None))
            
        where_clause = " AND ".join(conditions)
        sql = f"DELETE FROM {self.__table__} WHERE {where_clause};"
        
        print(f"Executing SQL: {sql}")
        
        with sqlite3.connect('orm_test.db') as conn:
            conn.execute(sql, tuple(args))
            conn.commit()
            print("Record deleted successfully!")

    def update(self, **kwargs):
        """Updates specific columns for this object and saves to the database."""
        # 1. Identify the row using the CURRENT state of the object before we change it
        conditions = []
        where_args = []
        for key in self.__mappings__.keys():
            conditions.append(f"{key} = ?")
            where_args.append(getattr(self, key, None))
        
        where_clause = " AND ".join(conditions)
        
        # 2. Build the SET clause for the new values
        set_clauses = []
        set_args = []
        for key, value in kwargs.items():
            # Update the Python object in memory
            setattr(self, key, value)
            # Prepare the SQL update
            set_clauses.append(f"{key} = ?")
            set_args.append(value)
            
        set_clause = ", ".join(set_clauses)
        sql = f"UPDATE {self.__table__} SET {set_clause} WHERE {where_clause};"
        
        print(f"Executing SQL: {sql}")
        
        # Combine the SET values and WHERE values for the parameterized query
        final_args = tuple(set_args + where_args)
        
        with sqlite3.connect('orm_test.db') as conn:
            conn.execute(sql, final_args)
            conn.commit()
            print("Record updated successfully!")        