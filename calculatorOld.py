import tkinter
from math import sqrt

# Button values
buttonValues = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

rightSymbols = ["÷", "×", "-", "+", "="]
topSymbols = ["AC", "+/-", "%"]

# Button constants
ROWS = len(buttonValues) # 5
COLUMNS = len(buttonValues[0]) # 4

# Colour constants
LIGHTGREY = "#D4D4D2"
BLACK = "#1C1C1C"
DARKGREY = "#505050"
ORANGE = "#FF9500"
WHITE = "white"


# Window setup
window = tkinter.Tk() # Creates window
window.title("Calculator")
window.resizable(False, False)

# Frame setup
frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45), background=BLACK,
                      foreground=WHITE, anchor="e", width=COLUMNS)

label.grid(row=0, column=0, columnspan=COLUMNS, sticky="we")

# Creates the buttons
for row in range(ROWS):
    for column in range(COLUMNS):
        value = buttonValues[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=COLUMNS-1, height=1,
                                command=lambda value=value: buttonClicked(value))

        if value in topSymbols:
            button.config(foreground=BLACK, background=LIGHTGREY)
        elif value in rightSymbols:
            button.config(foreground=WHITE, background=ORANGE)
        else:
            button.config(foreground=WHITE, background=DARKGREY)

        button.grid(row=row+1, column=column)

frame.pack()


# A+B, A-B, A*B, A/B
A = "0"
operator = None
B = None

# Clears values and operators
def clearAll():
    global A, operator, B
    A = "0"
    operator = None
    B = None

# Removes excess decimal zero
def removeDecimal(num):
    if num % 1 == 0:
        num = int(num)
    else:
        num = '%.6f'%(num)

    return str(num)


# Controls when a button is clicked
def buttonClicked(value):
    global topSymbols, rightSymbols, label, A, B, operator

    if value in rightSymbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    label["text"] = removeDecimal(numA + numB)
                elif operator == "-":
                    label["text"] = removeDecimal(numA - numB)
                elif operator == "×":
                    label["text"] = removeDecimal(numA * numB)
                elif operator == "÷":
                    if numB != 0:
                        label["text"] = removeDecimal(numA / numB)

                clearAll()

        elif value in "+-×÷":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
            
            operator = value

    elif value in topSymbols:
        if value == "AC":
            clearAll()
            label["text"] = "0"

        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = removeDecimal(result)

        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = removeDecimal(result)

    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value

        elif value == "√":
            if A is not None:
                A = label["text"]
                label["text"] = removeDecimal(sqrt(float(A)))

        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value # Replace 0
            else:
                label["text"] += value # Append digit


# Center the window
window.update() # Updates window with new size dimensions
windowWidth = window.winfo_width()
windowHeight = window.winfo_height()
screenWidth = window.winfo_screenwidth()
screenHeight = window.winfo_screenheight()

windowX = int((screenWidth/2) - (windowWidth/2))
windowY = int((screenHeight/2) - (windowHeight/2))

# Format "(w)x(h)+(x)+(y)"
window.geometry(f"{windowWidth}x{windowHeight}+{windowX}+{windowY}")

window.mainloop()