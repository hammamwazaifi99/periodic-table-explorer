import tkinter as tk
from tkinter import messagebox


# Element data:
# Symbol, Atomic Number, Row, Column

elements = [
    ("H", 1, 1, 1), ("He", 2, 1, 18),

    ("Li", 3, 2, 1), ("Be", 4, 2, 2),
    ("B", 5, 2, 13), ("C", 6, 2, 14),
    ("N", 7, 2, 15), ("O", 8, 2, 16),
    ("F", 9, 2, 17), ("Ne", 10, 2, 18),

    ("Na", 11, 3, 1), ("Mg", 12, 3, 2),
    ("Al", 13, 3, 13), ("Si", 14, 3, 14),
    ("P", 15, 3, 15), ("S", 16, 3, 16),
    ("Cl", 17, 3, 17), ("Ar", 18, 3, 18),

    ("K", 19, 4, 1), ("Ca", 20, 4, 2),
    ("Sc", 21, 4, 3), ("Ti", 22, 4, 4),
    ("V", 23, 4, 5), ("Cr", 24, 4, 6),
    ("Mn", 25, 4, 7), ("Fe", 26, 4, 8),
    ("Co", 27, 4, 9), ("Ni", 28, 4, 10),
    ("Cu", 29, 4, 11), ("Zn", 30, 4, 12),
    ("Ga", 31, 4, 13), ("Ge", 32, 4, 14),
    ("As", 33, 4, 15), ("Se", 34, 4, 16),
    ("Br", 35, 4, 17), ("Kr", 36, 4, 18),

    ("Rb", 37, 5, 1), ("Sr", 38, 5, 2),
    ("Y", 39, 5, 3), ("Zr", 40, 5, 4),
    ("Nb", 41, 5, 5), ("Mo", 42, 5, 6),
    ("Tc", 43, 5, 7), ("Ru", 44, 5, 8),
    ("Rh", 45, 5, 9), ("Pd", 46, 5, 10),
    ("Ag", 47, 5, 11), ("Cd", 48, 5, 12),
    ("In", 49, 5, 13), ("Sn", 50, 5, 14),
    ("Sb", 51, 5, 15), ("Te", 52, 5, 16),
    ("I", 53, 5, 17), ("Xe", 54, 5, 18),

    ("Cs", 55, 6, 1), ("Ba", 56, 6, 2),

    ("La", 57, 9, 3), ("Ce", 58, 9, 4),
    ("Pr", 59, 9, 5), ("Nd", 60, 9, 6),
    ("Pm", 61, 9, 7), ("Sm", 62, 9, 8),
    ("Eu", 63, 9, 9), ("Gd", 64, 9, 10),
    ("Tb", 65, 9, 11), ("Dy", 66, 9, 12),
    ("Ho", 67, 9, 13), ("Er", 68, 9, 14),
    ("Tm", 69, 9, 15), ("Yb", 70, 9, 16),
    ("Lu", 71, 9, 17),

    ("Hf", 72, 6, 4), ("Ta", 73, 6, 5),
    ("W", 74, 6, 6), ("Re", 75, 6, 7),
    ("Os", 76, 6, 8), ("Ir", 77, 6, 9),
    ("Pt", 78, 6, 10), ("Au", 79, 6, 11),
    ("Hg", 80, 6, 12), ("Tl", 81, 6, 13),
    ("Pb", 82, 6, 14), ("Bi", 83, 6, 15),
    ("Po", 84, 6, 16), ("At", 85, 6, 17),
    ("Rn", 86, 6, 18),

    ("Fr", 87, 7, 1), ("Ra", 88, 7, 2),

    ("Ac", 89, 10, 3), ("Th", 90, 10, 4),
    ("Pa", 91, 10, 5), ("U", 92, 10, 6),
    ("Np", 93, 10, 7), ("Pu", 94, 10, 8),
    ("Am", 95, 10, 9), ("Cm", 96, 10, 10),
    ("Bk", 97, 10, 11), ("Cf", 98, 10, 12),
    ("Es", 99, 10, 13), ("Fm", 100, 10, 14),
    ("Md", 101, 10, 15), ("No", 102, 10, 16),
    ("Lr", 103, 10, 17),

    ("Rf", 104, 7, 4), ("Db", 105, 7, 5),
    ("Sg", 106, 7, 6), ("Bh", 107, 7, 7),
    ("Hs", 108, 7, 8), ("Mt", 109, 7, 9),
    ("Ds", 110, 7, 10), ("Rg", 111, 7, 11),
    ("Cn", 112, 7, 12), ("Nh", 113, 7, 13),
    ("Fl", 114, 7, 14), ("Mc", 115, 7, 15),
    ("Lv", 116, 7, 16), ("Ts", 117, 7, 17),
    ("Og", 118, 7, 18)
]


# Element information:
# Name, Atomic Mass, Category

element_info = {
    "H": ("Hydrogen", "1.008", "Nonmetal"),
    "He": ("Helium", "4.0026", "Noble Gas"),
    "Li": ("Lithium", "6.94", "Alkali Metal"),
    "Be": ("Beryllium", "9.0122", "Alkaline Earth Metal"),
    "B": ("Boron", "10.81", "Metalloid"),
    "C": ("Carbon", "12.011", "Nonmetal"),
    "N": ("Nitrogen", "14.007", "Nonmetal"),
    "O": ("Oxygen", "15.999", "Nonmetal"),
    "F": ("Fluorine", "18.998", "Halogen"),
    "Ne": ("Neon", "20.180", "Noble Gas"),
    "Na": ("Sodium", "22.990", "Alkali Metal"),
    "Mg": ("Magnesium", "24.305", "Alkaline Earth Metal"),
    "Al": ("Aluminium", "26.982", "Post-transition Metal"),
    "Si": ("Silicon", "28.085", "Metalloid"),
    "P": ("Phosphorus", "30.974", "Nonmetal"),
    "S": ("Sulfur", "32.06", "Nonmetal"),
    "Cl": ("Chlorine", "35.45", "Halogen"),
    "Ar": ("Argon", "39.948", "Noble Gas"),
    "K": ("Potassium", "39.098", "Alkali Metal"),
    "Ca": ("Calcium", "40.078", "Alkaline Earth Metal"),
    "Sc": ("Scandium", "44.956", "Transition Metal"),
    "Ti": ("Titanium", "47.867", "Transition Metal"),
    "V": ("Vanadium", "50.942", "Transition Metal"),
    "Cr": ("Chromium", "51.996", "Transition Metal"),
    "Mn": ("Manganese", "54.938", "Transition Metal"),
    "Fe": ("Iron", "55.845", "Transition Metal"),
    "Co": ("Cobalt", "58.933", "Transition Metal"),
    "Ni": ("Nickel", "58.693", "Transition Metal"),
    "Cu": ("Copper", "63.546", "Transition Metal"),
    "Zn": ("Zinc", "65.38", "Transition Metal"),
    "Ga": ("Gallium", "69.723", "Post-transition Metal"),
    "Ge": ("Germanium", "72.630", "Metalloid"),
    "As": ("Arsenic", "74.922", "Metalloid"),
    "Se": ("Selenium", "78.971", "Nonmetal"),
    "Br": ("Bromine", "79.904", "Halogen"),
    "Kr": ("Krypton", "83.798", "Noble Gas"),
    "Rb": ("Rubidium", "85.468", "Alkali Metal"),
    "Sr": ("Strontium", "87.62", "Alkaline Earth Metal"),
    "Y": ("Yttrium", "88.906", "Transition Metal"),
    "Zr": ("Zirconium", "91.224", "Transition Metal"),
    "Nb": ("Niobium", "92.906", "Transition Metal"),
    "Mo": ("Molybdenum", "95.95", "Transition Metal"),
    "Tc": ("Technetium", "98", "Transition Metal"),
    "Ru": ("Ruthenium", "101.07", "Transition Metal"),
    "Rh": ("Rhodium", "102.91", "Transition Metal"),
    "Pd": ("Palladium", "106.42", "Transition Metal"),
    "Ag": ("Silver", "107.87", "Transition Metal"),
    "Cd": ("Cadmium", "112.41", "Transition Metal"),
    "In": ("Indium", "114.82", "Post-transition Metal"),
    "Sn": ("Tin", "118.71", "Post-transition Metal"),
    "Sb": ("Antimony", "121.76", "Metalloid"),
    "Te": ("Tellurium", "127.60", "Metalloid"),
    "I": ("Iodine", "126.90", "Halogen"),
    "Xe": ("Xenon", "131.29", "Noble Gas"),
    "Cs": ("Caesium", "132.91", "Alkali Metal"),
    "Ba": ("Barium", "137.33", "Alkaline Earth Metal"),
    "La": ("Lanthanum", "138.91", "Lanthanide"),
    "Ce": ("Cerium", "140.12", "Lanthanide"),
    "Pr": ("Praseodymium", "140.91", "Lanthanide"),
    "Nd": ("Neodymium", "144.24", "Lanthanide"),
    "Pm": ("Promethium", "145", "Lanthanide"),
    "Sm": ("Samarium", "150.36", "Lanthanide"),
    "Eu": ("Europium", "151.96", "Lanthanide"),
    "Gd": ("Gadolinium", "157.25", "Lanthanide"),
    "Tb": ("Terbium", "158.93", "Lanthanide"),
    "Dy": ("Dysprosium", "162.50", "Lanthanide"),
    "Ho": ("Holmium", "164.93", "Lanthanide"),
    "Er": ("Erbium", "167.26", "Lanthanide"),
    "Tm": ("Thulium", "168.93", "Lanthanide"),
    "Yb": ("Ytterbium", "173.05", "Lanthanide"),
    "Lu": ("Lutetium", "174.97", "Lanthanide"),
    "Hf": ("Hafnium", "178.49", "Transition Metal"),
    "Ta": ("Tantalum", "180.95", "Transition Metal"),
    "W": ("Tungsten", "183.84", "Transition Metal"),
    "Re": ("Rhenium", "186.21", "Transition Metal"),
    "Os": ("Osmium", "190.23", "Transition Metal"),
    "Ir": ("Iridium", "192.22", "Transition Metal"),
    "Pt": ("Platinum", "195.08", "Transition Metal"),
    "Au": ("Gold", "196.97", "Transition Metal"),
    "Hg": ("Mercury", "200.59", "Transition Metal"),
    "Tl": ("Thallium", "204.38", "Post-transition Metal"),
    "Pb": ("Lead", "207.2", "Post-transition Metal"),
    "Bi": ("Bismuth", "208.98", "Post-transition Metal"),
    "Po": ("Polonium", "209", "Post-transition Metal"),
    "At": ("Astatine", "210", "Halogen"),
    "Rn": ("Radon", "222", "Noble Gas"),
    "Fr": ("Francium", "223", "Alkali Metal"),
    "Ra": ("Radium", "226", "Alkaline Earth Metal"),
    "Ac": ("Actinium", "227", "Actinide"),
    "Th": ("Thorium", "232.04", "Actinide"),
    "Pa": ("Protactinium", "231.04", "Actinide"),
    "U": ("Uranium", "238.03", "Actinide"),
    "Np": ("Neptunium", "237", "Actinide"),
    "Pu": ("Plutonium", "244", "Actinide"),
    "Am": ("Americium", "243", "Actinide"),
    "Cm": ("Curium", "247", "Actinide"),
    "Bk": ("Berkelium", "247", "Actinide"),
    "Cf": ("Californium", "251", "Actinide"),
    "Es": ("Einsteinium", "252", "Actinide"),
    "Fm": ("Fermium", "257", "Actinide"),
    "Md": ("Mendelevium", "258", "Actinide"),
    "No": ("Nobelium", "259", "Actinide"),
    "Lr": ("Lawrencium", "266", "Actinide"),
    "Rf": ("Rutherfordium", "267", "Transition Metal"),
    "Db": ("Dubnium", "268", "Transition Metal"),
    "Sg": ("Seaborgium", "269", "Transition Metal"),
    "Bh": ("Bohrium", "270", "Transition Metal"),
    "Hs": ("Hassium", "277", "Transition Metal"),
    "Mt": ("Meitnerium", "278", "Transition Metal"),
    "Ds": ("Darmstadtium", "281", "Transition Metal"),
    "Rg": ("Roentgenium", "282", "Transition Metal"),
    "Cn": ("Copernicium", "285", "Transition Metal"),
    "Nh": ("Nihonium", "286", "Post-transition Metal"),
    "Fl": ("Flerovium", "289", "Post-transition Metal"),
    "Mc": ("Moscovium", "290", "Post-transition Metal"),
    "Lv": ("Livermorium", "293", "Post-transition Metal"),
    "Ts": ("Tennessine", "294", "Halogen"),
    "Og": ("Oganesson", "294", "Noble Gas")
}


# Colors for element categories

category_colors = {
    "Nonmetal": "#A8DADC",
    "Noble Gas": "#CDB4DB",
    "Alkali Metal": "#FFADAD",
    "Alkaline Earth Metal": "#FFD6A5",
    "Metalloid": "#FDFFB6",
    "Halogen": "#BDB2FF",
    "Post-transition Metal": "#CAFFBF",
    "Transition Metal": "#9BF6FF",
    "Lanthanide": "#FFC6FF",
    "Actinide": "#F1C0E8"
}


# Store the element labels so we can show, hide, and select them
element_widgets = {}
selected_symbol = None


# Function to show element information in the details panel

def show_element_details(symbol, number):
    name, mass, category = element_info[symbol]

    details_name.config(text=name)
    details_symbol.config(text=symbol)
    details_number.config(text=str(number))
    details_mass.config(text=mass)
    details_category.config(text=category)

    # Remove the selection border from the previous element
    for old_symbol, old_widget in element_widgets.items():
        old_category = element_info[old_symbol][2]
        old_widget.config(
            relief="solid",
            bd=1,
            bg=category_colors[old_category]
        )

    # Highlight the selected element
    selected_widget = element_widgets[symbol]
    selected_widget.config(
        relief="solid",
        bd=3,
        bg=category_colors[category]
    )


# Function to select an element

def select_element(symbol, number):
    current_filter = category_var.get()
    element_category = element_info[symbol][2]

    # Show all categories if the selected element is hidden by the filter
    if current_filter != "All Categories" and current_filter != element_category:
        category_var.set("All Categories")
        apply_category_filter()

    show_element_details(symbol, number)


# Function to search by element name, symbol, or atomic number

def search_element(event=None):
    search_text = search_entry.get().strip().lower()

    if search_text == "":
        messagebox.showinfo("Search", "Please enter an element name, symbol, or atomic number.")
        return

    for symbol, number, row, column in elements:
        name, mass, category = element_info[symbol]

        if (search_text == symbol.lower()
                or search_text == name.lower()
                or search_text == str(number)):
            select_element(symbol, number)
            return

    messagebox.showinfo("Search", "No element found. Please try again.")


# Function to clear the search box

def clear_search():
    search_entry.delete(0, tk.END)


# Function to filter elements by category

def apply_category_filter():
    selected_category = category_var.get()

    for symbol, number, row, column in elements:
        element_category = element_info[symbol][2]
        element_widget = element_widgets[symbol]

        if selected_category == "All Categories" or selected_category == element_category:
            element_widget.grid()
        else:
            element_widget.grid_remove()

    # Show the separated-row labels only when all elements are visible
    if selected_category == "All Categories":
        lanthanide_label.grid()
        actinide_label.grid()
    else:
        lanthanide_label.grid_remove()
        actinide_label.grid_remove()


# Create the main window

window = tk.Tk()
window.title("Periodic Table Explorer")
window.geometry("1450x850")
window.minsize(1150, 700)
window.configure(bg="#F2F2F2")


# Main title

title_label = tk.Label(
    window,
    text="Periodic Table Explorer",
    font=("Arial", 24, "bold"),
    bg="#F2F2F2",
    fg="#222222"
)
title_label.pack(pady=(15, 8))


# Search and category filter area

control_frame = tk.Frame(window, bg="#F2F2F2")
control_frame.pack(pady=10)

search_label = tk.Label(
    control_frame,
    text="Search:",
    font=("Arial", 11, "bold"),
    bg="#F2F2F2"
)
search_label.grid(row=0, column=0, padx=5)

search_entry = tk.Entry(
    control_frame,
    width=25,
    font=("Arial", 11)
)
search_entry.grid(row=0, column=1, padx=5)
search_entry.bind("<Return>", search_element)

search_button = tk.Button(
    control_frame,
    text="Search",
    font=("Arial", 10, "bold"),
    command=search_element
)
search_button.grid(row=0, column=2, padx=5)

clear_button = tk.Button(
    control_frame,
    text="Clear",
    font=("Arial", 10),
    command=clear_search
)
clear_button.grid(row=0, column=3, padx=5)

filter_label = tk.Label(
    control_frame,
    text="Category Filter:",
    font=("Arial", 11, "bold"),
    bg="#F2F2F2"
)
filter_label.grid(row=0, column=4, padx=(25, 5))

categories = ["All Categories"] + list(category_colors.keys())
category_var = tk.StringVar(value="All Categories")

category_menu = tk.OptionMenu(
    control_frame,
    category_var,
    *categories,
    command=lambda selected: apply_category_filter()
)
category_menu.config(font=("Arial", 10), width=23)
category_menu.grid(row=0, column=5, padx=5)


# Main content area: periodic table on the left and details on the right

content_frame = tk.Frame(window, bg="#F2F2F2")
content_frame.pack(padx=10, pady=5, fill="both", expand=True)

left_frame = tk.Frame(content_frame, bg="#F2F2F2")
left_frame.pack(side="left", padx=5, pady=5)

right_frame = tk.Frame(
    content_frame,
    bg="white",
    relief="solid",
    bd=1,
    padx=18,
    pady=18
)
right_frame.pack(side="right", padx=15, pady=10, anchor="n", fill="y")


# Periodic table frame

table_frame = tk.Frame(left_frame, bg="#F2F2F2")
table_frame.pack(padx=5, pady=5)


# Create one clickable label for each element

for symbol, number, row, column in elements:
    name, mass, category = element_info[symbol]

    element_widget = tk.Label(
        table_frame,
        text=f"{symbol}\n{number}",
        width=7,
        height=3,
        font=("Arial", 10, "bold"),
        bg=category_colors[category],
        fg="#222222",
        relief="solid",
        bd=1
    )

    element_widget.grid(
        row=row,
        column=column,
        padx=3,
        pady=3
    )

    element_widget.bind(
        "<Button-1>",
        lambda event, s=symbol, n=number: select_element(s, n)
    )

    element_widgets[symbol] = element_widget


# Labels for lanthanides and actinides

lanthanide_label = tk.Label(
    table_frame,
    text="Lanthanides",
    font=("Arial", 9, "bold"),
    bg="#F2F2F2"
)
lanthanide_label.grid(row=9, column=1, padx=5)

actinide_label = tk.Label(
    table_frame,
    text="Actinides",
    font=("Arial", 9, "bold"),
    bg="#F2F2F2"
)
actinide_label.grid(row=10, column=1, padx=5)


# Color legend

legend_title = tk.Label(
    left_frame,
    text="Color Legend",
    font=("Arial", 14, "bold"),
    bg="#F2F2F2"
)
legend_title.pack(pady=(12, 5))

legend_frame = tk.Frame(left_frame, bg="#F2F2F2")
legend_frame.pack(pady=3)

for index, (category, color) in enumerate(category_colors.items()):
    legend_item = tk.Frame(legend_frame, bg="#F2F2F2")
    legend_item.grid(
        row=index // 5,
        column=index % 5,
        padx=8,
        pady=4,
        sticky="w"
    )

    color_box = tk.Label(
        legend_item,
        text="  ",
        bg=color,
        relief="solid",
        bd=1
    )
    color_box.pack(side="left", padx=(0, 4))

    category_text = tk.Label(
        legend_item,
        text=category,
        font=("Arial", 8),
        bg="#F2F2F2"
    )
    category_text.pack(side="left")


# Element details panel

details_title = tk.Label(
    right_frame,
    text="Element Details",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#222222"
)
details_title.pack(pady=(5, 20))

details_symbol = tk.Label(
    right_frame,
    text="?",
    font=("Arial", 42, "bold"),
    bg="white",
    fg="#333333"
)
details_symbol.pack(pady=5)

details_name = tk.Label(
    right_frame,
    text="Select an element",
    font=("Arial", 15, "bold"),
    bg="white",
    fg="#333333",
    wraplength=230
)
details_name.pack(pady=8)

details_number = tk.Label(
    right_frame,
    text="Atomic Number: -",
    font=("Arial", 11),
    bg="white",
    anchor="w"
)
details_number.pack(fill="x", pady=8)

details_mass = tk.Label(
    right_frame,
    text="Atomic Mass: -",
    font=("Arial", 11),
    bg="white",
    anchor="w"
)
details_mass.pack(fill="x", pady=8)

details_category = tk.Label(
    right_frame,
    text="Category: -",
    font=("Arial", 11),
    bg="white",
    anchor="w",
    wraplength=230
)
details_category.pack(fill="x", pady=8)


# Start the application

window.mainloop()
