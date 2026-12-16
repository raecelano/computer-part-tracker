class Computer:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def __str__(self):
        return f"Computer Name: {self.name}\n Price: ${self.price}"
        
class Part(Computer):
    def __init__(self, name, kind, price):
        self.name = name
        self.kind = kind
        self.price = price
    def __str__(self):
        return f"Added {self.name} to your PC. This is a {self.kind} that costs ${self.price}."
        