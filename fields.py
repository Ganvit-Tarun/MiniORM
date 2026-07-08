class Field:
    def __init__(self, column_type):
        self.column_type = column_type
        
    def __repr__(self):
        return f"<{self.__class__.__name__}:{self.column_type}>"

class StringField(Field):
    def __init__(self):
        super().__init__('VARCHAR(255)')

class IntField(Field):
    def __init__(self):
        super().__init__('INTEGER')