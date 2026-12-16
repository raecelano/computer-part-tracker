# computer-part-tracker

Dataset courtesy of https://github.com/docyx/pc-part-dataset

## Project Description
This project is a utility for users to analyze a database of computer parts. It will store information such as part type, prices, quantity, and quality.
It allows users to "build" their own computers using the parts in the database, keeping track of price along the way. This helps users make better informed purchases on hardware that matches their specific use case.

## Dependencies
* ``python``
* ``pandas``
* jupyter notebook

## Project Requirements (Part 1)
### Classes
* ``Computer``: Stores information about the user's created computer. An instance is created when the user creates and names a computer in ``buildapc()``. The name, price, and parts of the computer are stored and updated accordingly. Methods include ()
* ``Part``: Subclass of ``Computer``. Stores information about the user's selected parts, including their name, type, and price. Methods include ()

### Functions
* ``buildapc``: This function allows the user to "build a PC", stored as an instance of the ``Computer`` class, using the parts within the database. It uses the ``return_part_data()`` function above to allow the user to find parts they need. The user can save parts to their PC, stored both as key-pairs in a dictionary and as an instance of the ``Part`` class.
* ``return_part_data``: This function prompts the user to navigate to a specific computer part, first by prompting them for the type of part and then by prompting them for the specific part of that type. Once the user selects a part, the function returns the information about it.

### Libraries
* ``pandas``: Used to process the database csv files.

### Exception Handling
* **Try/Except:**

### Data I/O
Data is read from the relevant .csv database file by the ``pandas`` library and is used to create a dataframe that is parsed by both main functions.

### Loop Statements
* ``for``:
* ``while``:

### If Statements

### Mutable Types
* **Dictionary**
* **List**

### Immutable Types
* **Number**
* **String**

### Operator Overloads
* ``__str__()``: Used in the ``Part`` class in order to print the name, type, and price of the relevant part when called to print.

### Docstrings, Headers, and Comments
Each function and class contains a docstring that explains the purpose of the given object. Each file contains a header containing relevant information such as the names of the authors, the date, and the file name. Meaningful comments are present in the code in order to properly describe the algorithms and methods used.

### __name__

## Project Requirements (Part 2)

## Installation Instructions

## Project Video

## Credits
### Kayla Celano
kcelano@stevens.edu\
20019905

### Maxwell Friedman

