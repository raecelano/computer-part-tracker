

# Todo:
# - both classes
# - using one more external library (i used pandas)
# - one more exception handling method (i used try/except) and two pytest cases
# - __str__() and one more overload
# - actual nice formatted docstrings/headers/comments
# - __name__
# - a built-in library
# - filter()
# - getattr()

# libraries! :D
import pandas as pd
import numpy
import matplotlib

# list of pc parts (pretty names and file names) (is there a better way to store these?)


class Part:
    def __init__(self, name, kind, price, quantity):
        '''
        hello i am a docstring
        '''
        # maybe we could make subclasses for each part to account for different specs/attributes? or would that be doing too much
        # for now i'll add the general attributes that can be applied to any part
        self.name = name 
        self.type = kind 
        self.price = price
        self.quantity = quantity 
    


class Searcher:
    '''
    hello i am a docstring
    '''


# testing out pandas, we can reuse this logic for the print part list function
# noticing that when i run it, there are so many cpus that it skips the middle. 
# is there a way to show the full list to the user or would we have to split it up by other parameters (filtering by price, cores, etc) first
def test_pandas():
    '''
    hello i am a docstring ignore this function thanks
    '''
    print("i am returning the full dataset of cpus!")
    cpufull = pd.read_csv("data/cpu.csv")
    print(cpufull)
    print("i am returning only the names of the cpus!")
    cpunames = pd.read_csv("data/cpu.csv", usecols=["name"])
    print(cpunames)


# actual main code
# maybe add extra option called "view my built PCs?"
