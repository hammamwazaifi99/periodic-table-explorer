# Periodic Table Explorer

**Course:** SE307 – Programming with Python  
**Topic Code:** SE307-92

## 1. Student Information

| Name | Student Number | GitHub Username |
|---|---|---|
| Hammam Khalid N Wadhaifi | 230205910 | [hammamwazaifi99](https://github.com/hammamwazaifi99) |

## 2. Project Description

Periodic Table Explorer is a desktop application developed using Python and Tkinter. The purpose of this project is to provide an interactive and organized way to explore the chemical elements of the periodic table.

The application displays the 118 chemical elements according to their positions in the periodic table. Users can select elements to view their information, search for specific elements, and filter the table based on element categories.

The project applies Python programming concepts to develop a graphical application that makes chemical element information easier to access and understand.

## 3. Main Features

The application provides the following features:

- **Interactive Periodic Table:** Displays all 118 chemical elements in their corresponding positions.
- **Element Search:** Allows users to search using the element name, chemical symbol, or atomic number.
- **Element Details:** Displays the selected element's name, symbol, atomic number, atomic mass, and category.
- **Color Coding:** Uses different colors to distinguish between element categories.
- **Color Legend:** Explains the colors used for the different element categories.
- **Category Filter:** Allows users to display elements belonging to a selected category or return to all categories.

## 4. Technologies Used

- **Python 3:** Used as the main programming language for the application.
- **Tkinter:** Used to develop the graphical user interface and interactive components.

Tkinter is included with Python, so no additional third-party Python packages are required.

## 5. Installation and Running

### Requirements

- Python 3 installed on the computer.
- Tkinter available in the Python installation.

### Installation Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/hammamwazaifi99/periodic-table-explorer.git
   ```

2. Navigate to the project folder:

   ```bash
   cd periodic-table-explorer
   ```

3. Run the application:

   ```bash
   python3 main.py
   ```

   On Windows, the following command can be used:

   ```bash
   py main.py
   ```

After running the command, the application window will open.

## 6. Data Sources

The element information is stored directly in the Python source code.

The application includes information about the 118 chemical elements, such as:

- Element names
- Chemical symbols
- Atomic numbers
- Atomic masses
- Element categories

The application does not require an external database or API to operate. The element information is accessed directly from the data structures defined in `main.py`.

## 7. Project Structure

The repository contains the following files:

```text
Periodic-Table-Explorer/
│
├── main.py
├── README.md
└── .gitignore
```

### File Description

- **main.py:** Contains the element data, category colors, graphical interface, search functionality, category filtering, and element details.
- **README.md:** Provides the project description, features, installation instructions, and documentation.
- **.gitignore:** Specifies files and folders that should not be tracked by Git, such as Python cache files.

## 8. Testing

The application was tested to check that its main functions work correctly.

The following tests were performed:

| Test Case | Expected Result | Test Result |
|---|---|---|
| Application Startup | The main application window opens successfully. | Passed |
| Display Periodic Table | All 118 elements are displayed. | Passed |
| Search by Name | The correct element is found using its name. | Passed |
| Search by Symbol | The correct element is found using its chemical symbol. | Passed |
| Search by Atomic Number | The correct element is found using its atomic number. | Passed |
| Element Details | The selected element's information is displayed. | Passed |
| Color Legend | Element category colors are displayed correctly. | Passed |
| Category Filter | Elements are filtered according to the selected category. | Passed |
| Reset Filter | All elements are displayed again. | Passed |
| GitHub Installation Test | The project is cloned from GitHub and runs successfully. | Passed |

The application was also tested by cloning the GitHub repository into a separate folder and running `main.py` from the downloaded copy.

## 9. Student Contribution

This is an individual project developed by **Hammam Khalid N Wadhaifi**.

The project work included organizing the chemical element information, developing the periodic table interface, implementing the search functionality, creating the element details panel, adding category filtering and color coding, and testing the application.

## 10. External Code, Libraries, and AI Tools

The following programming tools and resources were used:

Python: Used as the main programming language.

Tkinter: Used to create the graphical user interface.

ChatGPT (OpenAI): Used for assistance during code development and debugging, selecting HEX color codes for element categories, and discussing the visual arrangement of the periodic table interface.

The application uses Python and Tkinter and does not depend on external APIs or additional third-party Python packages.

11. Presentation Video

The presentation video will demonstrate the application, explain its main features, and show how the program works.

Video Link: [To be added after uploading the presentation video]