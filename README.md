# computer-part-tracker

Dataset courtesy of https://github.com/docyx/pc-part-dataset

## Project Description
This project is a utility for users to analyze a database of computer parts. It will store information such as part type, prices, quantity, and quality.
It allows users to "build" their own computers using the parts in the database, keeping track of price along the way. This helps users make better informed purchases on hardware that matches their specific use case.

## Dependencies
* ``python`` version 3.14, 3.13, or 3.12.
* ``pandas``
* ``numpy``
* Jupyter notebook, Google Colab, or any IDE that can run .ipynb files.

## Project Requirements (Part 1)
### Classes
1. ``Computer``: Stores information about the user's created computer. An instance is created when the user creates and names a computer in ``buildapc()``. The name, price, and parts of the computer are stored and updated accordingly. Methods include ()
2. ``Part``: Subclass of ``Computer``. Stores information about the user's selected parts, including their name, type, and price. Methods include ()

### Functions
1. ``buildapc``: This function allows the user to "build a PC", stored as an instance of the ``Computer`` class, using the parts within the database. It uses the ``return_part_data()`` function above to allow the user to find parts they need. The user can save parts to their PC, stored both as key-pairs in a dictionary and as an instance of the ``Part`` class. When the user is finished building their PC, the dictionary will be converted into a .csv file.
2. ``return_part_data``: This function prompts the user to navigate to a specific computer part, first by prompting them for the type of part and then by prompting them for the specific part of that type. Once the user selects a part, the function returns the information about it.
3. ``read_pc_data``: This function prompts the user to select a PC that they have previously created and returns the specs of the given PC.

### Libraries
* ``pandas``: Used to process the database csv files.
* ``numpy``:

### Exception Handling
1. **Try/Except:**: Used to catch value errors in sections requiring user input.

### Data I/O
Data is read from the relevant .csv database file by the ``pandas`` library and is used to create a dataframe that is parsed by both main functions.

### Loop Statements
* ``for``: used to determine valid indices for menu choices as well as to efficiently enumerate and list all computer part types in the database.
* ``while``: used primarily in menu logic in order to handle user inputs

### ``if`` Statements
``if`` statements are used to handle user input in order to execute the intended block of code.

### Mutable Types
1. **Dictionary:** the ``my_pc`` dictionary is used to store the name and price of user-created computers as well as the name, price, and properties of the computer parts. The dictionary is updated with new entries and prices when a new part is added.
2. **List:** the ``pc_parts`` and ``pc_parts_filename`` lists are used to store the types of PC parts available in the database. It assists in reading the correct part database requested by the user.

### Immutable Types
1. **Number**
2. **String**

### Operator Overloads
1. ``__str__()``: Used in the ``Part`` class in order to print the name, type, and price of the relevant part when called to print.

### Docstrings, Headers, and Comments
* Each function and class contains a docstring that explains the purpose of the given object. Each file contains a header containing relevant information such as the names of the authors, the date, and the file name. Meaningful comments are present in the code in order to properly describe the algorithms and methods used.

### ``__name__``

## Project Requirements (Part 2)
### Dictionary Comprehension
* The ``my_pc`` dictionary is created and manipulated within the ``buildapc()`` function.

### Built-In Library

### Special Function
* ``filter()``:

### ``getattr()`` Function


## Installation Instructions
### 1. Download the Repository
#### By Cloning:
Run this command in your terminal:

    git clone https://github.com/raecelano/computer-part-tracker
    cd computer-part-tracker
    
#### By Downloading the .zip File:
1. Click on the green **Code** button at the top of this repository and select "Download ZIP". 
2. Extract the downloaded .zip file using Windows Explorer (Windows), Finder (Mac), or another file browser of your choice.

### 2. Install Dependencies
Run this command in your terminal to install all required dependencies:
    pip install pandas numpy

### 3. Open ``main.ipynb``
1. Open Jupyter Notebook, Google Colab, or another IDE of your choice.
2. Click on ``File -> Open Folder``.
3. Select the ``computer-part-tracker`` folder.
4. Once the folder is opened, select ``main.ipynb``.

### 4. Run the Notebook Cells
Click on "Restart All and Run" in order to start the program.


## Project Video
<https://youtu.be/Uq4psP7bzgk>

## Credits
### Kayla Celano
kcelano@stevens.edu\
20019905

### Maxwell Friedman

