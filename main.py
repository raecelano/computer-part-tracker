# hello i dont know what im doing but thats okay!
# we probably need a header here

# libraries! :D
import pandas as pd
import numpy

print("Hi")

# testing out pandas
def test_pandas():
    print("i am returning the full dataset of cpus!")
    cpufull = pd.read_csv("data/cpu.csv")
    print(cpufull)
    print("i am returning only the names of the cpus!")
    cpunames = pd.read_csv("data/cpu.csv", usecols=["name"])
    print(cpunames)
test_pandas()