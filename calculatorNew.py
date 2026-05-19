import tkinter
from math import sqrt

class Calculator:

    def __init__(self):
        # Button values
        self.button_values = [
            ["AC", "+/-", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "√", "="]
        ]

        self.operators = ["÷", "×", "-", "+", "="]
        self.functions = ["AC", "+/-", "%", "√"]

        # Button constants
        self.ROWS = len(self.button_values) # 5
        self.COLUMNS = len(self.button_values[0]) # 4

        # Colour constants
        self.LIGHTGREY = "#D4D4D2"
        self.BLACK = "#1C1C1C"
        self.DARKGREY = "#505050"
        self.ORANGE = "#FF9500"
        self.WHITE = "white"

        # A+B, A-B, A*B, A/B
        self.clear_all()

        self.build_ui()
        self.run()


    def build_ui(self):
        # Window setup
        self.window = tkinter.Tk() # Creates window
        self.window.title("Calculator")
        self.window.resizable(False, False)

        # Frame setup
        self.frame = tkinter.Frame(self.window)
        self.label = tkinter.Label(self.frame, text="0", font=("Arial", 45), background=self.BLACK,
                            foreground=self.WHITE, anchor="e", width=self.COLUMNS)

        self.label.grid(row=0, column=0, columnspan=self.COLUMNS, sticky="we")

        # Creates the buttons
        for row in range(self.ROWS):
            for column in range(self.COLUMNS):
                value = self.button_values[row][column]
                button = tkinter.Button(self.frame, text=value, font=("Arial", 30),
                                        width=self.COLUMNS-1, height=1,
                                        command=lambda value=value: self.button_clicked(value))

                if value in self.functions:
                    button.config(foreground=self.BLACK, background=self.LIGHTGREY)
                elif value in self.operators:
                    button.config(foreground=self.WHITE, background=self.ORANGE)
                else:
                    button.config(foreground=self.WHITE, background=self.DARKGREY)

                button.grid(row=row+1, column=column)

        self.frame.pack()

        # Center the window
        self.window.update() # Updates window with new size dimensions
        window_width = self.window.winfo_width()
        window_height = self.window.winfo_height()
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()

        window_x = int((screen_width/2) - (window_width/2))
        window_y = int((screen_height/2) - (window_height/2))

        # Format "(w)x(h)+(x)+(y)"
        self.window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")


    # Clears values and operators
    def clear_all(self):
        self.num = ""
        self.nums = []
        self.ops = []
        self.cleared = True

    # Removes excess decimal zero
    def remove_decimal(self, num):
        if num % 1 == 0:
            num = int(num)
        else:
            num = f"{num:.6g}"

        return str(num)
    
    def calculate(self):
        try:
            total = float(self.nums[0])

            for i in range(len(self.ops)):
                self.nums[i+1], total = float(self.nums[i+1]), float(total)

                match self.ops[i]:
                    case "+":
                        total = self.remove_decimal(total+self.nums[i+1])
                    case "-":
                        total = self.remove_decimal(total-self.nums[i+1])
                    case "×":
                        total = self.remove_decimal(total*self.nums[i+1])
                    case "÷":
                        total = self.remove_decimal(total/self.nums[i+1])

        except Exception as e:
            return "Error"
        
        return total


    # Controls when a button is clicked
    def button_clicked(self, value):
        # Operator logic
        if value in self.operators:
            self.nums.append(self.num)

            if value == "=":
                result = self.calculate()
                self.label["text"] = result
                self.clear_all()

            else:
                self.num = ""
                self.ops.append(value)
                self.cleared = True
                
        # Functions logic
        elif value in self.functions:
            try:
                if value == "AC":
                    self.clear_all()
                    result = "0"

                elif value == "+/-":
                    result = self.remove_decimal(float(self.label["text"]) * -1)

                elif value == "%":
                    result = self.remove_decimal(float(self.label["text"]) / 100)

                elif value == "√":
                    result = self.remove_decimal(sqrt(float(self.label["text"])))

            except ValueError:
                result = "Error"
                self.clear_all()
            
            self.label["text"] = result

        # Digits & . logic
        else:
            if value == ".":
                if value not in self.label["text"]:
                    self.num += value
                    self.label["text"] += value          
                    
            else:
                self.num += value

                if self.cleared:
                    self.label["text"] = value # Replace the "0"
                    self.cleared = False

                else:
                    self.label["text"] += value # Append digit

    
    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    calculator = Calculator()