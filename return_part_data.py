# Names: Kayla Celano, Maxwell Friedman
# Date: 12/16/26
# File Name: return_part_data.ipynb

import pandas as pd

# List of pc parts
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
    
def return_part_data():
    '''
    This function prompts the user to navigate to a specific computer part, first by prompting them for the type of part and then by prompting them for the specific part of that type. Once the user selects a part, the function returns the information about it.
    '''
    # Todo:
    # - filtering parts by parameters

    input_message = "select the kind of part from the list below or enter q to quit:\n"

    for index, item in enumerate(pc_parts):     # prints list of parts as a numbered list
        input_message += f'{index + 1}. {item}\n'
    input_message += 'Your choice (enter number or press q to quit):'
    user_input_num = ''
    selected_option = None

    valid_numbers = [str(i) for i in range(1, len(pc_parts) + 1)]

    if user_input_num == "q":
        return

    while user_input_num not in valid_numbers:
        print(input_message)
        user_input_num = input()
<<<<<<< HEAD
        if user_input_num not in valid_numbers and user_input_num != "q":
=======
        if user_input_num == 'q' or user_input_num == 'Q': # Checks if user quits the program
            break
        elif user_input_num not in valid_numbers: # Checks if number input is valid
>>>>>>> 701d4d4856d8f9d7912a85ae49d8d9df6a5e57bf
            print(f"Invalid input. Please enter a number between 1 and {len(pc_parts)}.")
        else:
            selected_index = int(user_input_num) - 1    # The selected number is matched with the PC part at that position in the pc_parts list
            selected_option_pretty = pc_parts[selected_index]
            selected_option = pc_parts_filename[selected_index]
            
            print(f"Please select a {selected_option_pretty} from the list below or enter q to quit.")
            partcsv = pd.read_csv(f"data/{selected_option}.csv").fillna(100) # making all NaN values 100 to account for missing data
            print(partcsv) # Displays the list of parts to the user

<<<<<<< HEAD
    selected_index = int(user_input_num) - 1
    selected_option_pretty = pc_parts[selected_index]
    selected_option = pc_parts_filename[selected_index]
    
    print(f"Please select a {selected_option_pretty} from the list below or enter q to quit.")
    partcsv = pd.read_csv(f"data/{selected_option}.csv").fillna(100) # just making all NaN values 100
    print(partcsv)

    while True:
        part_selection_index = input()
        if part_selection_index == "q":
            return
        try:
            part_selection_index = int(part_selection_index)
            valid_index = [int(i) for i in range(0, len(partcsv.index))]
            if part_selection_index in valid_index:
                part_selection = partcsv.loc[int(part_selection_index)]
                part_selection_name = partcsv.loc[int(part_selection_index), "name"]
                part_selection_price = partcsv.loc[int(part_selection_index), "price"]
                print (part_selection)
                return selected_option, selected_option_pretty, partcsv, part_selection, part_selection_index, part_selection_name, part_selection_price
            else:
                print("Invalid, please try again!")
        except ValueError:
            print(f"Input is not a number, please try again!")
=======
            while True:
                try:
                    part_selection_index = input()
                    valid_index = [int(i) for i in range(0, len(partcsv.index))]
                    if part_selection_index == 'q' or part_selection_index == 'Q': # checks if user quits the dialogue
                        break
                    elif int(part_selection_index) in valid_index:
                        part_selection = partcsv.loc[int(part_selection_index)] # selects the correct part, and records its name and price
                        part_selection_name = partcsv.loc[int(part_selection_index), "name"]
                        part_selection_price = partcsv.loc[int(part_selection_index), "price"]
                        print (part_selection)
                        return selected_option, selected_option_pretty, partcsv, part_selection, part_selection_index, part_selection_name, part_selection_price
                        break
                    else:
                        print("invalid, please try again!")
                except ValueError:
                    print("This is not a number, please try again!")
>>>>>>> 701d4d4856d8f9d7912a85ae49d8d9df6a5e57bf
