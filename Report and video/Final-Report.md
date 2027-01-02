# Periodic Table Explorer
### SE307 – Programming with Python
**Project Topic Code:** SE307-92

**Student Name:** Hammam Khalid N Wadhaifi  
**Student ID:** 230205910  
**GitHub Username:** hammamwazaifi99  
**Project Type:** Individual Project

---

## 1. Introduction and Problem Definition

The periodic table is one of the most important tools used in chemistry. It organizes all known chemical elements according to their atomic numbers and properties. Each element has its own symbol, atomic number, atomic mass, and category. Although the periodic table contains a lot of useful information, finding a specific element or comparing different elements can sometimes be difficult, especially for students who are still learning about chemistry.

The purpose of this project is to make exploring the periodic table easier by developing an interactive desktop application using Python. The application is called **Periodic Table Explorer**. It provides a simple way for users to view chemical elements, search for specific elements, and access their basic information.

The program displays all 118 chemical elements in a layout similar to the standard periodic table. Instead of only showing the elements as a static table, users can interact with them by clicking on an element to view its information. They can also use the search bar to find an element by its name, chemical symbol, or atomic number.

Another important part of the application is the use of different colors to represent element categories. This makes it easier to recognize the categories visually. The application also includes a category filter, which allows users to display elements from a specific category instead of viewing the entire table.

The main idea behind the project was to create a program that is useful, easy to understand, and simple to operate. It also provided an opportunity to practice Python programming concepts and use them in a practical application.

## 2. Project Objectives

The main objective of this project is to develop an interactive periodic table that allows users to explore chemical elements through a graphical interface.

The specific objectives are:

- To display all 118 chemical elements in an organized periodic table layout.
- To represent each element using its chemical symbol and atomic number.
- To allow users to search for elements using their name, symbol, or atomic number.
- To display additional information when an element is selected.
- To organize elements into different categories.
- To use different colors to make the categories easier to recognize.
- To provide a color legend that explains the meaning of the category colors.
- To allow users to filter the periodic table according to a selected category.
- To provide a clear and user-friendly graphical interface.
- To apply Python concepts such as lists, dictionaries, functions, conditions, and loops.

These objectives helped define the main features of the application and guided the development process.

## 3. System Design and Interface

The application was designed as a desktop program using Python's Tkinter library. Tkinter was selected because it is included with Python and provides the basic components needed to create a graphical user interface.

The main window contains the periodic table and several additional components. Each component has a specific purpose and helps the user interact with the application.

### 3.1 Main Window

When the application starts, the main window opens and displays the periodic table interface. The window was designed with enough space to show the elements and the additional controls without making the layout too crowded.

The interface includes a title, search tools, a category filter, the periodic table, a color legend, and an element details panel.

The main goal of the layout was to keep the important information visible and make the different functions easy to find.

### 3.2 Periodic Table Display

The periodic table is the main part of the application. It contains all 118 chemical elements arranged according to their positions in the periodic table.

Each element is represented by a small box that displays its chemical symbol and atomic number. The elements are placed using their row and column positions, which helps the application maintain the general structure of the standard periodic table.

The lanthanides and actinides are displayed in separate rows below the main table. This arrangement makes the interface more organized and avoids making the main table unnecessarily wide.

Users can click on any element to select it and view its information.

### 3.3 Search Bar

The search bar was added to make finding elements faster. Users do not need to look through all the elements manually. They can enter the name of an element, its chemical symbol, or its atomic number.

For example, entering "Oxygen", "O", or "8" can be used to find Oxygen.

After a matching element is found, the application selects it and displays its information in the details panel.

A Clear button is also available to remove the previous search text. This allows users to perform another search without manually deleting the previous input.

### 3.4 Element Details Panel

The element details panel displays information about the element selected by the user.

The information includes:

- **Element Name:** The full name of the selected chemical element.
- **Symbol:** The chemical symbol used to represent the element.
- **Atomic Number:** The number that identifies the element.
- **Atomic Mass:** The stored atomic mass of the element.
- **Category:** The group or category to which the element belongs.

This feature makes the application more useful because users can access the information directly without searching through another source.

When a different element is selected, the panel is updated automatically to show the new information.

### 3.5 Color Legend

The application uses different colors to distinguish between element categories. The color legend explains which color belongs to each category.

This feature makes the periodic table easier to understand visually. Instead of reading the category of every element separately, users can look at the color of the element and compare it with the legend.

The colors are stored in a dictionary so that they can be managed in one place and used consistently throughout the interface.

### 3.6 Category Filter

The category filter allows users to display elements that belong to a selected category.

For example, when a category is selected, the application hides elements that do not belong to that category. This helps users focus on a specific group of elements.

The user can also select "All Categories" to return to the complete periodic table.

This feature works together with the search and element selection functions, making the application more flexible.

## 4. Implementation and Main Code Decisions

The project was developed using Python 3. The graphical interface was created using Tkinter, and the messagebox module was used to display messages when needed.

The application stores the element information directly in the Python source code. It does not depend on an external database or API to display the elements.

During development, the code was divided into different data structures and functions. This made the program easier to organize and helped keep each function responsible for a specific task.

### 4.1 Storing Element Information

Two main data structures are used to store the information about the chemical elements.

The first is a list called `elements`. It contains the chemical symbol, atomic number, row, and column of each element. The row and column values are important because they determine where each element appears in the periodic table.

The second is a dictionary called `element_info`. It stores the additional information for each element, including its full name, atomic mass, and category.

Using a list and a dictionary makes it easier to organize and access the information. For example, when a user selects an element, the program can use its symbol to find the corresponding information in the dictionary.

### 4.2 Category Colors

The `category_colors` dictionary is used to store the colors assigned to the different element categories.

Each category has a HEX color code. These colors are used when creating the element labels and when displaying the color legend.

Using a dictionary for the colors was a practical decision because it avoids repeating color values in different parts of the code. It also makes changing a category color easier if the interface needs to be updated.

### 4.3 Creating the Element Widgets

The elements are displayed using Tkinter labels. Each label shows the element's symbol and atomic number.

The labels are arranged using the grid layout. The row and column information stored in the element list is used to place each element in the correct position.

The program also stores the created element widgets in a dictionary called `element_widgets`. This makes it possible to access the widgets later when the user selects an element or applies a category filter.

Each element label has a click event connected to the selection function. This allows the user to interact directly with the periodic table.

### 4.4 Selecting an Element and Displaying Details

The `select_element()` function is responsible for handling the selection of an element.

When the user clicks on an element, the function checks whether the element is currently visible. If the selected element is hidden because of the active category filter, the application changes the filter back to "All Categories" so that the selected element can be displayed.

After that, the `show_element_details()` function updates the details panel.

This function displays the element's name, symbol, atomic number, atomic mass, and category. It also changes the appearance of the selected element to highlight it.

This approach allows users to identify the selected element easily and see its information without opening another window.

### 4.5 Search Functionality

The search feature is implemented using the `search_element()` function.

The function reads the text entered in the search field and checks whether it matches an element's name, symbol, or atomic number.

If a matching element is found, the application selects it and displays its information. If the search does not match any element, the program displays a message to inform the user that no matching element was found.

The `clear_search()` function is used to remove the text from the search field. This makes it easier to start a new search.

Supporting three search methods makes the application more convenient because users can search in the way that is easiest for them.

### 4.6 Category Filtering

The category filter is controlled by the `apply_category_filter()` function.

This function checks the category selected by the user and compares it with the category stored for each element.

If an element belongs to the selected category, it remains visible. Otherwise, it is hidden from the interface.

When the user selects "All Categories", the function displays all elements again.

The function also handles the separate labels for the lanthanides and actinides, so the interface remains organized when a category filter is applied.

### 4.7 Graphical Interface Components

Different Tkinter components were used to build the application.

Labels are used to display the element boxes, titles, and information. Entry fields are used for searching. Buttons allow users to perform actions, and an option menu is used to select an element category.

The `grid()` method is mainly used to arrange the periodic table, while the `pack()` method is used to organize other parts of the interface.

Finally, the `mainloop()` function keeps the application running and allows it to respond to user actions.

## 5. Testing and Results

After implementing the main features, the application was run several times to check whether the different parts worked correctly.

Testing was important because it helped confirm that the interface displayed the elements correctly and that users could interact with the main functions.

The following table summarizes the tests performed during development.

| Test | Expected Result | Result |
|---|---|---|
| Application startup | The main window opens correctly. | Passed |
| Periodic table display | All 118 elements appear in the table. | Passed |
| Search by name | The matching element is selected. | Passed |
| Search by symbol | The matching element is selected. | Passed |
| Search by atomic number | The matching element is selected. | Passed |
| Element details | The selected element's information is displayed. | Passed |
| Color legend | The category colors are displayed. | Passed |
| Category filter | Elements are displayed according to the selected category. | Passed |
| Clear search | The search field becomes empty. | Passed |
| Reset category filter | All elements become visible again. | Passed |
| GitHub clone test | The downloaded project runs successfully. | Passed |

### 5.1 Application Startup

The application was started from VS Code to check that the main window opened without errors.

The periodic table, search field, category filter, color legend, and details panel appeared correctly.

### 5.2 Search Testing

The search function was tested using different types of input, including element names, chemical symbols, and atomic numbers.

The purpose was to make sure that the application could find elements using all three methods.

### 5.3 Element Selection

Different elements were selected by clicking on their labels. The details panel updated to display the correct information for each selected element.

The selected element was also highlighted in the periodic table.

### 5.4 Category Filter Testing

The category filter was tested by selecting different categories and checking whether the displayed elements changed correctly.

The "All Categories" option was also tested to make sure that the complete periodic table could be displayed again.

### 5.5 GitHub Testing

A separate copy of the project was downloaded from the GitHub repository using Git.

The application was then started from the downloaded folder. It opened successfully, and a search for atomic number 3 displayed Lithium and its information.

This test helped confirm that the project files uploaded to GitHub could be downloaded and used.

Based on the tests performed, the main features of the application worked as expected.

## 6. Challenges and Solutions

During the development of the project, some parts required additional attention.

One of the main challenges was arranging the elements in the correct positions. The periodic table does not have a simple rectangular structure because some positions are empty and the lanthanides and actinides are usually displayed separately.

To solve this, row and column values were stored for each element. These values were then used to arrange the elements in the interface.

Another challenge was organizing the information for all 118 elements. Since every element has several properties, it was important to store the information in a structured way.

Lists and dictionaries were used to make the data easier to manage and access.

The interface also needed to display different colors for the element categories. A separate dictionary was used to store the category colors, which helped keep the color assignments consistent.

Another important part was making sure that the search and category filter worked together. For example, if a user searched for an element that was hidden by the current filter, the application needed to make that element visible before displaying its details.

These parts helped improve the organization of the code and the way the different features work together.

## 7. Limitations and Future Improvements

Although the application includes the main features required for exploring the periodic table, there are still some limitations.

First, all element information is stored directly in the Python source code. This means that changing or adding information requires editing the code manually. A future version could use a separate data file to make updating the information easier.

Second, the application currently displays basic information about each element. It does not include additional scientific properties such as electron configuration, melting point, boiling point, density, or common uses.

Another limitation is that the search function is based on matching the entered text with the stored element information. It could be improved in the future by supporting partial searches and suggestions while the user is typing.

The application could also include additional features, such as:

- More scientific information about each element.
- A more detailed element information window.
- Partial search and automatic suggestions.
- A comparison feature that allows users to compare two elements.
- Improved interface customization.
- Additional educational information about element properties.

These improvements could make the application more useful for students and other users who want to learn more about chemical elements.

## 8. Individual Contribution

This was an individual project. The development work included planning the application, organizing the element information, creating the graphical interface, and implementing the main features.

The main areas of work included:

- Creating the periodic table layout and arranging the 118 elements.
- Organizing element information using Python data structures.
- Implementing the element selection and details panel.
- Developing the search functionality.
- Implementing the category filter.
- Adding the color legend and category colors.
- Testing the application and checking the main features.
- Preparing the project documentation and README file.
- Uploading and updating the project files on GitHub.

The final contribution description should be consistent with the actual work completed and the GitHub commit history.

## 9. External Code, Libraries, and AI Tools

### Programming Language

Python 3 was used as the main programming language for developing the application.

### Libraries

The project uses Tkinter to create the graphical user interface. The `messagebox` module is also used to display messages to the user.

These modules are part of Python's standard library, so no additional third-party packages are required to run the application.

### External Code

The project does not require an external database or API to run. The element information is stored directly in the Python source code.

### AI Tools

ChatGPT was used as an assistance tool during development. It helped with the debugging and discussing the interface layout and category colors, and preparing project documentation.

The application was reviewed and tested during development to check that its main functions worked correctly.

### Data Sources

The element names, symbols, atomic numbers, atomic masses, and categories are stored directly in the Python source code.

The original source used to collect or verify this information should be identified and acknowledged here, including its link and applicable terms of use.

## 10. Conclusion

The Periodic Table Explorer project provided an opportunity to apply the Python programming concepts learned during the SE307 course in a practical application.

The application combines different programming concepts, including lists, dictionaries, functions, conditions, and graphical interface components, to create an interactive periodic table.

Users can view the 118 chemical elements, search for elements by name, symbol, or atomic number, select an element to view its information, and filter the table according to element categories.

The testing process showed that the main features worked as expected, including the search function, element details panel, category filter, and color legend. The project was also downloaded from GitHub and tested successfully.

Overall, the project achieved its main objectives and provided a simple way to explore chemical elements through a desktop application. It also helped improve practical programming skills and provided experience in organizing code, designing an interface, testing a program, and using GitHub to manage project files.

**Reference**

Brown, T. L., LeMay, H. E., Bursten, B. E., Murphy, C. J., Woodward, P. M., and Stoltzfus, M. W. (2022). *Chemistry: The Central Science* (15th ed.). Pearson.

This textbook was used as a chemistry reference for the periodic table and information about chemical elements.
---

**GitHub Repository:**  
https://github.com/hammamwazaifi99/periodic-table-explorer

