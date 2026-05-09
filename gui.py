import tkinter as tk
from tkinter import ttk, messagebox


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a temperature between Celsius, Fahrenheit, Kelvin, and Rankine."""
    from_unit = from_unit.upper()
    to_unit = to_unit.upper()

    # Convert input value to Celsius first
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5.0 / 9.0
    elif from_unit == "K":
        celsius = value - 273.15
    elif from_unit == "R":
        celsius = (value - 491.67) * 5.0 / 9.0
    else:
        raise ValueError(f"Unsupported from_unit: {from_unit}")

    # Convert Celsius to target unit
    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return celsius * 9.0 / 5.0 + 32
    elif to_unit == "K":
        return celsius + 273.15
    elif to_unit == "R":
        return celsius * 9.0 / 5.0 + 491.67
    else:
        raise ValueError(f"Unsupported to_unit: {to_unit}")


class TemperatureConverterGUI(tk.Tk):
    """Main GUI window for the temperature converter."""

    def __init__(self):
        super().__init__()
        self.title("Temperature Converter")
        self.resizable(False, False)

        self.units = ["C", "F", "K", "R"]

        self.create_widgets()

    def create_widgets(self):
        main_frame = ttk.Frame(self, padding="10")
        main_frame.grid(row=0, column=0)

        ttk.Label(main_frame, text="Enter value:").grid(row=0, column=0, sticky=tk.W)

        self.value_var = tk.StringVar()
        value_entry = ttk.Entry(main_frame, width=15, textvariable=self.value_var)
        value_entry.grid(row=0, column=1)

        ttk.Label(main_frame, text="From:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))

        self.from_var = tk.StringVar(value="C")
        from_menu = ttk.OptionMenu(main_frame, self.from_var, "C", *self.units)
        from_menu.grid(row=1, column=1, sticky=tk.W, pady=(5, 0))

        ttk.Label(main_frame, text="To:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))

        self.to_var = tk.StringVar(value="F")
        to_menu = ttk.OptionMenu(main_frame, self.to_var, "F", *self.units)
        to_menu.grid(row=2, column=1, sticky=tk.W, pady=(5, 0))

        convert_button = ttk.Button(main_frame, text="Convert", command=self.perform_conversion)
        convert_button.grid(row=3, column=0, columnspan=2, pady=10)

        self.result_var = tk.StringVar(value="Result will appear here")
        result_label = ttk.Label(main_frame, textvariable=self.result_var)
        result_label.grid(row=4, column=0, columnspan=2)

    def perform_conversion(self):
        try:
            value = float(self.value_var.get())
            from_unit = self.from_var.get()
            to_unit = self.to_var.get()

            result = convert_temperature(value, from_unit, to_unit)

            self.result_var.set(f"{value} °{from_unit} = {result:.2f} °{to_unit}")
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a valid number.")


def main():
    app = TemperatureConverterGUI()
    app.mainloop()


if __name__ == "__main__":
    main()