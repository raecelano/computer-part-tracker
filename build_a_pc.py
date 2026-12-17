# Names: Kayla Celano, Maxwell Friedman
# Date: 12/16/26
# File Name: build_a_pc.ipynb

import pandas as pd
import return_part_data
import classes

list_of_pcs = []
    
def buildapc():
    '''
    This function allows the user to "build a PC" using the parts within the database. It uses the return_part_data() function above to allow the user to find parts they need. The user can save parts to their PC, stored as key-pairs in a dictionary. When the user is finished, the dictionary is written to an external CSV file.
    '''
    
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
    pc_name = input()
    my_pc["name"] = pc_name # stores the PC's name within the dictionary.
    mypc = classes.Computer(pc_name, 0) # creates a new instance of class Computer with the PC's name and current price ($0)
    
    print(f"Next, it's time to pick out parts for {pc_name}.")
    
    while True:
        try:
            selected_option, selected_option_pretty, partcsv, part_selection, part_selection_index, part_selection_name, part_selection_price = return_part_data.return_part_data()
        except TypeError: # if the user quits out of return_part_data, the type of the above function will be None, which is caught by this try/except.
            break
        while True: 
            try: 
                print("Would you like to add this part to your list? (Y/N)\n")
                part_add_choice = input()
                # if yes, the part is added to dictionary, if no, the user is brought back to the part list
                if part_add_choice == "y" or part_add_choice == "Y":
                    # add part name to relevant dictionary section, append price
                    my_pc[f"{selected_option}"] = str(part_selection_name)
                    my_pc["price"] += int(part_selection_price)
                    pcpart = classes.Part(part_selection_name, selected_option_pretty, part_selection_price)
                    mypc.price += int(part_selection_price)
                    print(pcpart)
                    break
                elif part_add_choice == "n" or part_add_choice == "N":
                    # The part is not added and the user is brought back to the part list
                    print("The part will not be added.")
                    break
                else:
                    print("Invalid option")
            except ValueError:
                print("invalid!")
        
    # Creates a pandas dataframe from the my_pc dictionary
    my_pc = pd.DataFrame.from_dict(my_pc, orient='index')
    print(f"Your PC has been built! You can find its information in {pc_name}.csv")
    print(mypc)
    print(my_pc)
    # adds completed PC to the list of PCs.
    list_of_pcs.append(pc_name)
    # Saves dataframe to a new csv file with the name of the PC.
    my_pc.to_csv(f"{pc_name}.csv")


