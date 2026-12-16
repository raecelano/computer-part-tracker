class Computer:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        
class Part(Computer):
    def __init__(self, name, kind, price):
        self.name = name
        self.kind = kind
        self.price = price
        