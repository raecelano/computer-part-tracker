# Names: Kayla Celano, Maxwell Friedman
# Date: 12/16/26
# File Name: main.py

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
pc_parts = [
            "Case Accessory",
            "Case Fan",
            "Case",
            "CPU Cooler",
            "CPU",
            "External Hard Drive",
            "Fan Controller",
            "Headphones",
            "Internal Hard Drive",
            "Keyboard",
            "Memory/RAM",
            "Monitor",
            "Motherboard",
            "Mouse",
            "Optical Drive",
            "Operating System"
            "Power Supply",
            "Sound Card",
            "Speakers",
            "Thermal Paste",
            "UPS",
            "Video Card/GPU",
            "Webcam",
            "Wired Network Card",
            "Wireless Network Card"
]
pc_parts_filename = [
            "case-accessory",
            "case-fan",
            "case",
            "cpu-cooler",
            "cpu",
            "External-Hard-Drive",
            "Fan-Controller",
            "Headphones",
            "Internal-Hard-Drive",
            "Keyboard",
            "Memory",
            "Monitor",
            "Motherboard",
            "Mouse",
            "Optical-Drive",
            "os"
            "Power-Supply",
            "Sound-Card",
            "Speakers",
            "Thermal-Paste",
            "UPS",
            "Video-Card",
            "Webcam",
            "Wired-Network-Card",
            "Wireless-Network-Card"
]
    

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

def return_part_data():
    '''
    This function prompts the user to navigate to a specific computer part, first by prompting them for the type of part and then by prompting them for the specific part of that type. Once the user selects a part, the function returns the information about it.
    '''
    # Todo:
    # - filtering parts by parameters
    # - actually allowing user to exit by pressing q (i am stupid)
    
    input_message = "select the kind of part from the list below or enter q to quit:\n"
   
    for index, item in enumerate(pc_parts):
        input_message += f'{index + 1}. {item}\n'
    input_message += 'Your choice (enter number or press q to quit):'
    user_input_num = ''
    selected_option = None

    valid_numbers = [str(i) for i in range(1, len(pc_parts) + 1)]

    while user_input_num not in valid_numbers:
        user_input_num = input(input_message)
        if user_input_num not in valid_numbers:
            print(f"Invalid input. Please enter a number between 1 and {len(pc_parts)}.")

    selected_index = int(user_input_num) - 1
    selected_option_pretty = pc_parts[selected_index]
    selected_option = pc_parts_filename[selected_index]
    
    print(f"Please select a {selected_option_pretty} from the list below or enter q to quit.")
    partcsv = pd.read_csv(f"data/{selected_option}.csv").fillna(100) # just making all NaN values 100
    print(partcsv)

    while True:
        try:
            part_selection_index = int(input())
            valid_index = [int(i) for i in range(0, len(partcsv.index))]
            if part_selection_index in valid_index:
                part_selection = partcsv.loc[int(part_selection_index)]
                part_selection_name = partcsv.loc[int(part_selection_index), "name"]
                part_selection_price = partcsv.loc[int(part_selection_index), "price"]
                print (part_selection)
                return selected_option, partcsv, part_selection, part_selection_index, part_selection_name, part_selection_price
                break
            else:
                print("invalid, please try again!")
        except ValueError:
            print("This is not a number, please try again!")


def buildapc():
    '''
    This function allows the user to "build a PC" using the parts within the database. It uses the return_part_data() function above to allow the user to find parts they need. The user can save parts to their PC, stored as key-pairs in a dictionary. When the user is finished, the dictionary is written to an external CSV file.
    '''
    # make blank dictionary called pc to hold all the components (cpu, gpu, ram, etc) 
    # prompt user to select one then print out the component's list
    # user selects which one they want, the name is added to the dictionary
    # after user is done picking out part, prompt user to select another part
    # repeat (loop :D) until user selects "done"
    # print out dictionary, omitting blank entries

    # Todo:
    # - allow user to finish building their computer by pressing q
    # - print out dictionary in a pretty way WITHOUT any blank entries if possible (so if a user doesn't add a mouse to their build the "mouse" key wont show up)
    # - save dictionary as a csv somewhere
    
    my_pc = {
        "name": "",
        "price": 0,
        "case-accessory": "",
        "case-fan": "",
        "case": "",
        "cpu-cooler": "",
        "cpu": "",
        "extertnal-hard-drive": "",
        "fan-controller": "",
        "headphones": "",
        "internal-hard-drive": "",
        "keyboard": "",
        "memory": "",
        "monitor": "",
        "motherboard": "",
        "mouse": "",
        "optical-drive": "",
        "os": "",
        "power-supply": "",
        "sound-card": "",
        "speakers": "",
        "thermal-paste": "",
        "ups": "",
        "video-card": "",
        "webcam": "",
        "wired-network-card": "",
        "wireless-network-card": ""
    }
    
    print("welcome to the build a pc function!\n")
    print("let's start out by naming your pc build:\n")
    my_pc["name"] = input()
    print(f"next it's time to pick out parts for {my_pc["name"]}.")
    
    while True: 
        selected_option, partcsv, part_selection, part_selection_index, part_selection_name, part_selection_price = return_part_data()
        while True: 
            try: 
                part_add_choice = input("Would you like to add this part to your list? (Y/N)\n")
                # if yes then add to dictionary, if no then go back to part list
                if part_add_choice == "y" or part_add_choice == "Y":
                    print("yessss")
                    # add part name to relevant dictionary section, append price
                    my_pc[f"{selected_option}"] = str(part_selection_name)
                    my_pc["price"] += int(part_selection_price)
                    print(my_pc) # just to make sure everything is added properly, remove later
                    break
                elif part_add_choice == "n" or part_add_choice == "N":
                    print("nooooo")
                    break
                else:
                    print("Invalid option")
            except ValueError:
                print("invalid!")

        # ok then loop back to "select a part type or press q to quit" here i guess
        
        # print dictionary when done
    print(my_pc)
        # maybe write the dictionary to a csv file to show off? idk lol


# actual main code
# maybe add extra option called "view my built PCs?"
while True:
    print("Welcome to the Computer Part Tracker Program. What would you like to do?\n")
    print("1. Search for a part in the database\n2. Build my own PC\n3. View my built PCs\n4. Exit\n")
    choice = input()
    if choice == "1":
        return_part_data()
    elif choice == "2":
        buildapc()
    elif choice == "3":
        print("Viewing PCs:")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("invalid!")