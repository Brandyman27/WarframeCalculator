import tkinter as tk
from tkinter import ttk
import os
import json
import math #needed for literally ONE SINGLE CALCULATION

#Persistant data across runs

#Get the AppData\Roaming path (C:\Users\<Username>\AppData\Roaming)
appdata_dir = os.getenv('APPDATA')

#Define a dedicated folder for your app
app_folder = os.path.join(appdata_dir, 'Warframe Calculator')

#Create the folder if it doesn't exist yet
os.makedirs(app_folder, exist_ok=True)

#Define saved json
FILE_NAME = os.path.join(app_folder, "saved_theme.json")

#==========================================================================================================================

#Create the main window
root = tk.Tk()
root.title("Warframe Calculator")
root.geometry("600x600")
root.configure(bg="#02003d")

#Define Utility Functions

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()

def load_data():
    # Check if the save file exists before trying to read it
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {"theme": "0"}  #Default value

def save_and_close():
    global active_theme
    # Gather current text from the entry boxes
    data = {"theme": str(active_theme)}
    # Write the data to the JSON file
    with open(FILE_NAME, "w") as file:
        json.dump(data, file)

    root.destroy()

def app_theme(theme):
    global active_theme
    global menu_background
    global text_color
    global button_background
    match theme:
        case 0: #Navy
            menu_background = "#02003d"
            text_color = "#ffffff"
            button_background = "#0f0073"
        case 1: #Red
            menu_background = "#660000"
            text_color = "#ffffff"
            button_background = "#850000"
        case 2: #Purple
            menu_background = "#210040"
            text_color = "#ffffff"
            button_background = "#3a0070"
        case 3: #Black
            menu_background = "#000000"
            text_color = "#ffffff"
            button_background = "#191919"
        case 4: #White
            menu_background = "#ffffff"
            text_color = "#000000"
            button_background = "#c8c8c8"
        case 5: #Hot pink
            menu_background = "#ff00f2"
            text_color = "#000000"
            button_background = "#e600d9"
        case 6: #Dark pink
            menu_background = "#6e1e69"
            text_color = "#ffffff"
            button_background = "#80207a"
        case 7: #Light blue
            menu_background = "#016a87"
            text_color = "#ffffff"
            button_background = "#028cb3"
        case 8: #Orange
            menu_background = "#9e4a00"
            text_color = "#ffffff"
            button_background = "#ba5700"
        case 9: #Yellow
            menu_background = "#a88d02"
            text_color = "#000000"
            button_background = "#c4a400"
        case 10: #Dark green
            menu_background = "#124500"
            text_color = "#ffffff"
            button_background = "#185c00"
        case 11: #Lime green
            menu_background = "#3adb00"
            text_color = "#000000"
            button_background = "#33bf00"

    active_theme = theme

#Logic to catch 'X'ing out the window
root.protocol("WM_DELETE_WINDOW", save_and_close)

#Define Menus

def main_menu():
    #Initialize Theme
    root.configure(bg=menu_background)

    #Create and align theme select and logic

    #Dropdown logic
    def on_select_theme(event):
        theme_selection = combo.get()

        match(theme_selection):
            case "Navy":
                app_theme(0)
            case "Red":
                app_theme(1)
            case "Purple":
                app_theme(2)
            case "Black":
                app_theme(3)
            case "White":
                app_theme(4)
            case "Hot Pink":
                app_theme(5)
            case "Dark Pink":
                app_theme(6)
            case "Light Blue":
                app_theme(7)
            case "Orange":
                app_theme(8)
            case "Yellow":
                app_theme(9)
            case "Dark Green":
                app_theme(10)
            case "Lime Green":
                app_theme(11)

        
        clear_window()
        main_menu()

    #Defining the options
    themes = ["Navy", "Red", "Purple", "Hot Pink", "Dark Pink", "Light Blue", "Orange", "Yellow", "Dark Green", "Lime Green", "Black", "White"]

    #Create the dropdown menu
    combo = ttk.Combobox(root, values=themes, state="readonly", style="Custom.TCombobox") #state="readonly" prevents users from typing custom text
    combo.set("Select a theme")  # Set placeholder text
    combo.pack(anchor="w", padx=15, pady=5)

    #make it work on click
    combo.bind("<<ComboboxSelected>>", on_select_theme)

    #Create and align title
    label = tk.Label(root, text="Please select a function", font=("Arial", 14), bg=menu_background, fg=text_color)
    label.pack(pady=15)

    #Create a container frame and set its background color
    button_frame = tk.Frame(root)
    button_frame.configure(bg=menu_background)
    
    #Pack the frame without a 'side' argument so it centers horizontally
    button_frame.pack(pady=20)

    #Align the buttons in the frame
    button1 = tk.Button(button_frame, text="Armor DR", bg=button_background, fg=text_color, command=on_click_DR)
    button1.pack(side=tk.LEFT, padx=5)
    button2 = tk.Button(button_frame, text="Effective HP", bg=button_background, fg=text_color, command=on_click_EHP)
    button2.pack(side=tk.LEFT, padx=5)
    button3 = tk.Button(button_frame, text="Enemy EHP", bg=button_background, fg=text_color, command=on_click_enemyEHP)
    button3.pack(side=tk.LEFT, padx=5)
    button4 = tk.Button(root, text="Quit", bg=button_background, fg=text_color, command=save_and_close)
    button4.pack(pady=5)

    #Style data for dropdown

    #Create a Style object and switch to 'clam' so colors aren't locked by the OS
    style = ttk.Style()
    style.theme_use("clam")

    #Configure the Combobox colors to match your existing theme variables
    style.configure(
        "Custom.TCombobox",
        fieldbackground=button_background,  # Main box background
        background=button_background,  # Drop-down arrow button background
        foreground=text_color,  # Text color
        arrowcolor=text_color,  # Color of the little triangle arrow
    )

    #Override the default gray background that 'readonly' forces
    style.map(
        "Custom.TCombobox",
        fieldbackground=[("readonly", button_background)],
        foreground=[("readonly", text_color)],
        selectbackground=[
            ("readonly", button_background)
        ],  # Removes blue text highlight when clicked
        selectforeground=[("readonly", text_color)],
    )
    root.option_add("*TCombobox*Listbox.background", button_background)
    root.option_add("*TCombobox*Listbox.foreground", text_color)

#Define actions for the menu buttons

def on_click_DR():
    clear_window()
    DR_menu()

def on_click_EHP():
    clear_window()
    EHP_menu()

def on_click_enemyEHP():
    clear_window()
    enemy_EHP_menu()
    

def DR_menu():
    global label

    def submit():
        #Retrieve the text from the Entry widget
        global label
        armor = armor_var.get()
        #Attempt to convert to integer
        try: 
            armor = int(armor)
        except:
            armor = -1

        #Calculate DR and display
        if armor == -1:
            label.config(text="I\'m sorry, that wasn\'t a valid number")
    
        else:
            damageReduction = armor / (armor + 300)
            damageReduction = damageReduction * 100
            label.config(text=f"Your damage reduction is: {damageReduction:.2f}%")

    def menu():
        clear_window()
        main_menu()

    #Create variable for storing input
    armor_var=tk.StringVar()

    #Create and align title
    label = tk.Label(root, text="Please enter armor as a number:", font=("Arial", 14), bg=menu_background, fg=text_color)
    label.pack(pady=15)

    #Create and align input box
    armor_entry = entry = tk.Entry(root, textvariable = armor_var, width=30, bg=button_background, fg=text_color, insertbackground=text_color)
    entry.pack(pady=10)

    #Create submit button
    submit_btn = tk.Button(root, text="Submit", bg=button_background, fg=text_color, command=submit)
    submit_btn.pack(pady=5)

    #Create return button
    return_btn = tk.Button(root, text ="Return to menu", bg=button_background, fg=text_color, command=menu)
    return_btn.pack(pady=10)




def enemy_EHP_menu():
    global label

    def submit():
        #Retrieve the text from the Entry widget
        global label
        health = health_var.get()
        shield = shield_var.get()
        armor = armor_var.get()
        #Attempt to convert to integers
        try: 
            health = int(health)
        except:
            health = -1

        try: 
            shield = int(shield)
        except:
            shield = -1

        try: 
            armor = int(armor)
        except:
            armor = -1

        #Calculate DR and display
        if ((armor == -1) or (shield == -1) or (health == -1)):
            label.config(text="I\'m sorry, a number you entered was invalid")
    
        else:
            effectiveHealth = health * (1 / (1 - (0.9 * math.sqrt((armor/2700)))))
            totalEHP = effectiveHealth + shield
            label.config(text=f"The enemies EHP is: {effectiveHealth:.2f}\nTheir total EHP including shields is {totalEHP:.2f}")

    def menu():
        clear_window()
        main_menu()

    #Create variable for storing input
    health_var=tk.StringVar()
    shield_var=tk.StringVar()
    armor_var=tk.StringVar()

    #Create and align title
    label = tk.Label(root, text="Please enter health, shield, and armor as a number", font=("Arial", 14), bg=menu_background, fg=text_color)
    label.pack(pady=15)

    #Create and align input boxes and labels
    labelHealth = tk.Label(root, text="Health:", font=("Arial", 14), bg=menu_background, fg=text_color)
    labelHealth.pack(pady=15)
    health_entry = entry = tk.Entry(root, textvariable = health_var, width=30, bg=button_background, fg=text_color, insertbackground=text_color)
    entry.pack(pady=10)

    labelShield = tk.Label(root, text="Shield:", font=("Arial", 14), bg=menu_background, fg=text_color)
    labelShield.pack(pady=15)
    shield_entry = entry = tk.Entry(root, textvariable = shield_var, width=30, bg=button_background, fg=text_color, insertbackground=text_color)
    entry.pack(pady=10)

    labelArmor = tk.Label(root, text="Armor:", font=("Arial", 14), bg=menu_background, fg=text_color)
    labelArmor.pack(pady=15)
    armor_entry = entry = tk.Entry(root, textvariable = armor_var, width=30, bg=button_background, fg=text_color, insertbackground=text_color)
    entry.pack(pady=10)

    #Create submit button
    submit_btn = tk.Button(root, text="Submit", bg=button_background, fg=text_color, command=submit)
    submit_btn.pack(pady=5)

    #Create return button
    return_btn = tk.Button(root, text ="Return to menu", bg=button_background, fg=text_color, command=menu)
    return_btn.pack(pady=10)



def EHP_menu():
    global label
    
    def submit():
        #Retrieve the text from the Entry widget
        global label
        health = health_var.get()
        shield = shield_var.get()
        armor = armor_var.get()
        #Attempt to convert to integers
        try: 
            health = int(health)
        except:
            health = -1

        try: 
            shield = int(shield)
        except:
            shield = -1

        try: 
            armor = int(armor)
        except:
            armor = -1

        #Calculate DR and display
        if ((armor == -1) or (shield == -1) or (health == -1)):
            label.config(text="I\'m sorry, a number you entered was invalid")
    
        else:
            effectiveHealth = health / (1 - (armor / (armor + 300)))
            effectiveShield = shield / 0.75
            totalEHP = effectiveHealth + effectiveShield
            label.config(text=f"Your EHP is: {effectiveHealth:.2f}\nYour effective shields are {effectiveShield:.2f}\nYour total EHP is {totalEHP:.2f}")

    def menu():
        clear_window()
        main_menu()

    #Create variable for storing input
    health_var=tk.StringVar()
    shield_var=tk.StringVar()
    armor_var=tk.StringVar()

    #Create and align title
    label = tk.Label(root, text="Please enter enemy health, shield, and armor as a number", font=("Arial", 14), bg=menu_background, fg=text_color)
    label.pack(pady=15)

    #Create and align input boxes and labels
    labelHealth = tk.Label(root, text="Health:", font=("Arial", 14), bg=menu_background, fg=text_color)
    labelHealth.pack(pady=15)
    health_entry = entry = tk.Entry(root, textvariable = health_var, width=30, bg=button_background, fg=text_color, insertbackground=text_color)
    entry.pack(pady=10)

    labelShield = tk.Label(root, text="Shield:", font=("Arial", 14), bg=menu_background, fg=text_color)
    labelShield.pack(pady=15)
    shield_entry = entry = tk.Entry(root, textvariable = shield_var, width=30, bg=button_background, fg=text_color, insertbackground=text_color)
    entry.pack(pady=10)

    labelArmor = tk.Label(root, text="Armor:", font=("Arial", 14), bg=menu_background, fg=text_color)
    labelArmor.pack(pady=15)
    armor_entry = entry = tk.Entry(root, textvariable = armor_var, width=30, bg=button_background, fg=text_color, insertbackground=text_color)
    entry.pack(pady=10)

    #Create submit button
    submit_btn = tk.Button(root, text="Submit", bg=button_background, fg=text_color, command=submit)
    submit_btn.pack(pady=5)

    #Create return button
    return_btn = tk.Button(root, text ="Return to menu", bg=button_background, fg=text_color, command=menu)
    return_btn.pack(pady=10)


#Initial Menu Init
saved_data = load_data()
saved_theme = int(saved_data.get("theme", 0))  # Convert to int and default to 0 if missing

app_theme(saved_theme)
main_menu()

#Run the application event loop
root.mainloop()