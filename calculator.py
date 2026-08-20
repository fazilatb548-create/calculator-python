import tkinter as tk


# ==============================
# Calculator Functions
# ==============================

def button_click(value):
    current = display.get()

    if current == "0" or current == "Error":
        display.delete(0, tk.END)

    display.insert(tk.END, value)


def clear():
    display.delete(0, tk.END)
    display.insert(0, "0")


def backspace():
    current = display.get()

    if len(current) > 1:
        display.delete(len(current) - 1, tk.END)
    else:
        clear()


def calculate():
    try:
        expression = display.get()

        # Replace calculator symbols with Python operators
        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")

        result = eval(expression)

        # Remove unnecessary .0
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except ZeroDivisionError:
        display.delete(0, tk.END)
        display.insert(0, "Error")

    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")


def percentage():
    try:
        value = float(display.get())
        result = value / 100

        if result.is_integer():
            result = int(result)

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")


def plus_minus():
    try:
        value = float(display.get())
        value = -value

        if value.is_integer():
            value = int(value)

        display.delete(0, tk.END)
        display.insert(0, str(value))

    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# ==============================
# Main Window
# ==============================

window = tk.Tk()

window.title("Calculator")
window.geometry("360x550")
window.resizable(False, False)

# Dark background
window.configure(bg="#121212")


# ==============================
# Display
# ==============================

display = tk.Entry(
    window,
    font=("Segoe UI", 32),
    bg="#121212",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)

display.pack(
    fill="both",
    padx=20,
    pady=(30, 20),
    ipady=15
)

display.insert(0, "0")


# ==============================
# Button Frame
# ==============================

button_frame = tk.Frame(
    window,
    bg="#121212"
)

button_frame.pack(
    expand=True,
    fill="both",
    padx=15,
    pady=10
)


# ==============================
# Button Style
# ==============================

number_color = "#202020"
function_color = "#2cc9c9"
operator_color = "#2cc9c9"

number_font = ("Segoe UI", 18)
operator_font = ("Segoe UI", 18, "bold")


# ==============================
# Button Creation Function
# ==============================

def create_button(
    text,
    row,
    column,
    command,
    bg_color,
    columnspan=1
):

    button = tk.Button(
        button_frame,
        text=text,
        command=command,
        font=number_font,
        bg=bg_color,
        fg="white",
        activebackground="#555555",
        activeforeground="white",
        bd=0,
        relief="flat",
        cursor="hand2"
    )

    button.grid(
        row=row,
        column=column,
        columnspan=columnspan,
        sticky="nsew",
        padx=4,
        pady=4
    )


# ==============================
# Button Layout
# ==============================

# Row 0
create_button("CE", 0, 0, clear, function_color)
create_button("+/-", 0, 1, plus_minus, function_color)
create_button("%", 0, 2, percentage, function_color)
create_button("÷", 0, 3, lambda: button_click("÷"), operator_color)

# Row 1
create_button("7", 1, 0, lambda: button_click("7"), number_color)
create_button("8", 1, 1, lambda: button_click("8"), number_color)
create_button("9", 1, 2, lambda: button_click("9"), number_color)
create_button("×", 1, 3, lambda: button_click("×"), operator_color)

# Row 2
create_button("4", 2, 0, lambda: button_click("4"), number_color)
create_button("5", 2, 1, lambda: button_click("5"), number_color)
create_button("6", 2, 2, lambda: button_click("6"), number_color)
create_button("−", 2, 3, lambda: button_click("-"), operator_color)

# Row 3
create_button("1", 3, 0, lambda: button_click("1"), number_color)
create_button("2", 3, 1, lambda: button_click("2"), number_color)
create_button("3", 3, 2, lambda: button_click("3"), number_color)
create_button("+", 3, 3, lambda: button_click("+"), operator_color)

# Row 4
create_button("0", 4, 0, lambda: button_click("0"), number_color, 2)
create_button(".", 4, 2, lambda: button_click("."), number_color)
create_button("=", 4, 3, calculate, operator_color)


# ==============================
# Grid Configuration
# ==============================

for i in range(5):
    button_frame.rowconfigure(i, weight=1)

for i in range(4):
    button_frame.columnconfigure(i, weight=1)


# ==============================
# Start Application
# ==============================

window.mainloop()