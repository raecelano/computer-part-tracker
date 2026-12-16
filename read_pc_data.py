# Names: Kayla Celano, Maxwell Friedman
# Date: 12/16/26
# File Name: read_pc_data.py 

import classes
import pandas as pd
import build_a_pc

def read_pc_data():
    '''
    This function prompts the user to select a PC that they have previously created and returns the specs of the given PC.
    '''
    while True:
        print("Type the name of the PC you would like to view:\n")
        for item in build_a_pc.list_of_pcs:
            print(item)
        pc_choice = input()
        try:
            print(pd.read_csv(f"{pc_choice}.csv").dropna())     # prints .csv of the selected PC, omitting blank data entries.
            break
        except FileNotFoundError:   # Checks if the named PC exists
            print("This PC does not exist. Please try again.")
