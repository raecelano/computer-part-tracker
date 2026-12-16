# Names: Kayla Celano, Maxwell Friedman
# Date: 12/16/26
# File Name: build_a_pc.ipynb

import pandas as pd
import return_part_data
import classes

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
    pc_name = input()
    my_pc["name"] = pc_name
    mypc = classes.Computer(pc_name, 0)
    
    print(f"next it's time to pick out parts for {pc_name}.")
    
    while True: 
        selected_option, selected_option_pretty, partcsv, part_selection, part_selection_index, part_selection_name, part_selection_price = return_part_data.return_part_data()
        while True: 
            try: 
                print("Would you like to add this part to your list? (Y/N)\n")
                part_add_choice = input()
                # if yes then add to dictionary, if no then go back to part list
                if part_add_choice == "y" or part_add_choice == "Y":
                    print("The part has been added to your PC!")
                    # add part name to relevant dictionary section, append price
                    my_pc[f"{selected_option}"] = str(part_selection_name)
                    my_pc["price"] += int(part_selection_price)
                    print(my_pc) # just to make sure everything is added properly, remove later
                    pcpart = classes.Part(part_selection_name, selected_option_pretty, part_selection_price)
                    mypc.price += int(part_selection_price)
                    print(f"New Price: {mypc.price}")
                    break
                elif part_add_choice == "n" or part_add_choice == "N":
                    print("The part will not be added.")
                    break
                else:
                    print("Invalid option")
            except ValueError:
                print("invalid!")

        # ok then loop back to "select a part type or press q to quit" here i guess
        
        # print dictionary when done
    print(my_pc)
        # maybe write the dictionary to a csv file to show off? idk lol

