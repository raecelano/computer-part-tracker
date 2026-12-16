# computer-part-tracker
CPE 551 Project repo :)

dataset courtesy of https://github.com/docyx/pc-part-dataset

## Project Description
This project is a utility for users to analyze a database of computer parts. It will store information such as part type (CPU, GPU, RAM, storage, etc.), prices, quantity, and quality (storage size, power, etc.).
It allows users to "build" their own computers using the parts in the database, keeping track of price along the way. This helps users make better informed purchases on hardware that matches their specific use case.

## Dependencies
* python
* pandas
* jupyter notebook

## Project Requirements
The project will have numerous classes, such as a Part class, containing the part’s name, type, price, quantity, and other important information. These variables can be set or retrieved through functions. There will also be a Searcher class with variables for various search filters. The Searcher can have these filters set with functions, plus a function to retrieve every Part matching the Searcher’s filters. The project will meet the requirement of including meaningful functions by implementing one function that returns the full table of  information of a specified part, as well as by implementing a second function that effectively allows the user to “build” their own computer by selecting parts from the database, returning the full computer price and power specifications at the end. In order to meet the requirement for libraries, we will utilize matplotlib for plotting price trends as well as pandas and numpy to better manage parts of the database, such as summing up columns to get a total price of a user-defined computer. The program will include many try-except cases to catch errors in file loading, invalid inputs, and other bugs. Additionally, Pytest cases will be used to validate the Part and Searcher classes, as well as other classes that will be included. The ability for the user to read from and parse the database will also be included as a critical component of the project. The database information will be displayed by using for loops to iterate through the parts, and if statements will be used to filter out parts not matching the user’s search criteria. The project will utilize two mutable data types: dictionary (in order to implement the “build a computer” function) and list (in order to organize the specifications of a computer or computer part). Two immutable data types, string and number, will be used for the name and price of components respectively.The ___str___() overload will be used in order to represent part data as a string whenever needed. The project will include a proper docstring and header for every module, class, and function that will be implemented in order to make the code easily understandable to those who wish to view it. ___name___ will be utilized to keep track of modules currently being used.
The project will include comprehension of core data types including but not limited to dictionaries, strings, and lists. This will primarily be implemented in the “build a computer” function in order to return proper data to the user. The database will make use of the pandas library for storing part information and pricing in dataframes. The project will use the filter() function to filter parts based on a user’s search criteria. The getattr() function will be used to return specific attributes of user-defined computers.

## Installation Instructions

## Project Video

## Credits
### Kayla Celano
kcelano@stevens.edu
20019905

### Maxwell Friedman

