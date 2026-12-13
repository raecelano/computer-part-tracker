# hello i dont know what im doing but thats okay!
# we probably need a header here

# libraries! :D
import pandas as pd
import numpy

class Part(self, name, type, price, quantity):
    # maybe we could make subclasses for each part? or would that be doing too much
    print("hi")

class Searcher:
    print("hi")


print("Hi")

# testing out pandas, delete this function later i guess
# noticing that when i run it, there are so many cpus that it skips the middle. 
# is there a way to show the full list to the user or would we have to split it up by other parameters (filtering by price, cores, etc) first
# some cpus do not have a value for every parameter, should we just remove these for simplicity's sake?
def test_pandas():
    print("i am returning the full dataset of cpus!")
    cpufull = pd.read_csv("data/cpu.csv")
    print(cpufull)
    print("i am returning only the names of the cpus!")
    cpunames = pd.read_csv("data/cpu.csv", usecols=["name"])
    print(cpunames)
test_pandas()

def buildapc():
    print("hi")
    #todo: make blank dictionary called pc to hold all the components (cpu, gpu, ram, etc) 
    # prompt user to select one then print out the component's list
    # user selects which one they want, the name is added to the dictionary
    # iirc you can do nested dictionaries, so each component entry would have a dictionary with name and part-specific specs
    # after user is done picking out part, prompt user to select another part
    # repeat until user selects "done"
    # print out list of component names/price/attributes/etc, probably all in separate functions