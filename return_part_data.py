# Names: Kayla Celano, Maxwell Friedman
# Date: 12/16/26
# File Name: return_part_data.ipynb

import pandas as pd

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
    # - actually allowing user to exit by pressing q (i am stupid)
    

    input_message = "select the kind of part from the list below or enter q to quit:\n"

    for index, item in enumerate(pc_parts):
        input_message += f'{index + 1}. {item}\n'
    input_message += 'Your choice (enter number or press q to quit):'
    user_input_num = ''
    selected_option = None

    valid_numbers = [str(i) for i in range(1, len(pc_parts) + 1)]

    while user_input_num not in valid_numbers:
        print(input_message)
        user_input_num = input()
        if user_input_num == 'q' or user_input_num == 'Q':
            break
        elif user_input_num not in valid_numbers:
            print(f"Invalid input. Please enter a number between 1 and {len(pc_parts)}.")
        else:
            selected_index = int(user_input_num) - 1
            selected_option_pretty = pc_parts[selected_index]
            selected_option = pc_parts_filename[selected_index]
            
            print(f"Please select a {selected_option_pretty} from the list below or enter q to quit.")
            partcsv = pd.read_csv(f"data/{selected_option}.csv").fillna(100) # just making all NaN values 100
            print(partcsv)

            while True:
                try:
                    part_selection_index = input()
                    valid_index = [int(i) for i in range(0, len(partcsv.index))]
                    if part_selection_index == 'q' or part_selection_index == 'Q':
                        break
                    elif int(part_selection_index) in valid_index:
                        part_selection = partcsv.loc[int(part_selection_index)]
                        part_selection_name = partcsv.loc[int(part_selection_index), "name"]
                        part_selection_price = partcsv.loc[int(part_selection_index), "price"]
                        print (part_selection)
                        return selected_option, selected_option_pretty, partcsv, part_selection, part_selection_index, part_selection_name, part_selection_price
                        break
                    else:
                        print("invalid, please try again!")
                except ValueError:
                    print("This is not a number, please try again!")