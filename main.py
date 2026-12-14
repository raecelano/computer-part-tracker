# hello i dont know what im doing but thats okay!
# we probably need a header here

# libraries! :D
import pandas as pd
import numpy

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
    print("hi")


# testing out pandas, we can reuse this logic for the print part list function
# noticing that when i run it, there are so many cpus that it skips the middle. 
# is there a way to show the full list to the user or would we have to split it up by other parameters (filtering by price, cores, etc) first
# some cpus do not have a value for every parameter, should we just remove these for simplicity's sake?
# do we set a default price if the listed price is NaN this data kinda sucks but it was genuinely the only csv i could find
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
    hello i am a docstring
    '''
    # get list of component types (cpu, gpu, ram, etc) and prompt user to select one
    # return full list of part names under that specific component type
    # prompt user to pick one part
    # return full table of information for that specified part

def buildapc():
    '''
    hello i am a docstring
    '''
    # make blank dictionary called pc to hold all the components (cpu, gpu, ram, etc) 
    # prompt user to select one then print out the component's list
    # user selects which one they want, the name is added to the dictionary
    # after user is done picking out part, prompt user to select another part
    # repeat (loop :D) until user selects "done"
    # print out dictionary, omitting blank entries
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
    input_message = "select the kind of part from the list below or press 0 to exit:\n"
    # i need to add "or press 0 to exit" logic so ignore that part for now i guess

    # we gotta wrap some stuff in a loop here i think :v
    for index, item in enumerate(pc_parts):
        input_message += f'{index + 1}. {item}\n'
    input_message += 'Your choice (enter number): '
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

    print(f'\nYou picked: {selected_option_pretty}')
    # let user do some filtering on chosen part since the lists are way too long, then print out list of {selected_option}, place in list corresponds to place in dictionary if this has any help with shortening the switch case logic idk im bad at coding
    # right now i'm just going to output the full list
    
    partcsv = pd.read_csv(f"data/{selected_option}.csv")
    print(partcsv)

    # have user select part via index with logic similar to above. add name of part to relevant key-pair, and append price value to price entry in dictionary.
    # right now pandas outputs first index with 0 so i'd need to do plus one somewhere but idk how pandas works ARGH
    # loop back around to "select a part", rinse and repeat until user specifically exits loop with 0
    # once user exits, return dictionary (omitting any blank entries)
    # maybe write the dictionary to a csv file to show off? idk lol

# for testing
buildapc()