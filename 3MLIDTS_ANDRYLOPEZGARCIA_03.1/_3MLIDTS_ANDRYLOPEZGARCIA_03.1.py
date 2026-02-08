import tkinter as tk
from tkinter import messagebox

def radioButton_Selected():
    sel = rbSeleccion.get()

    if sel == "Celsius":
        tbCelsius.config(state="normal")
        tbFahrenheit.config(state="disabled")
        tbKelvin.config(state="disabled")
    elif sel == "Kelvin":
        tbCelsius.config(state="disabled")
        tbFahrenheit.config(state="disabled")
        tbKelvin.config(state="normal")
    elif sel == "Fahrenheit":
        tbCelsius.config(state="disabled")
        tbFahrenheit.config(state="normal")
        tbKelvin.config(state="disabled")

def btnCalculator_Click():
    try:
        if rbSeleccion.get() == "Celsius":
            tbCelsius.config(state="normal")
            tbKelvin.config(state="normal")
            tbFahrenheit.config(state="normal")

            tbFahrenheit.delete(0, tk.END)
            tbKelvin.delete(0, tk.END)

            celsius = float(tbCelsius.get())
            fahrenheit = (celsius * 9.0 / 5.0) + 32.0
            kelvin = celsius + 273.15

            tbFahrenheit.insert(0, round(fahrenheit, 2))
            tbKelvin.insert(0, round(kelvin, 2))

        elif rbSeleccion.get() == "Kelvin":
            tbCelsius.config(state="normal")
            tbKelvin.config(state="normal")
            tbFahrenheit.config(state="normal")

            tbCelsius.delete(0, tk.END)
            tbFahrenheit.delete(0, tk.END)

            kelvin = float(tbKelvin.get())
            celsius = kelvin - 273.15
            fahrenheit = (celsius * 9.0 / 5.0) + 32.0

            tbCelsius.insert(0, round(celsius, 2))
            tbFahrenheit.insert(0, round(fahrenheit, 2))

        elif rbSeleccion.get() == "Fahrenheit":
            tbCelsius.config(state="normal")
            tbKelvin.config(state="normal")
            tbFahrenheit.config(state="normal")

            tbCelsius.delete(0, tk.END)
            tbKelvin.delete(0, tk.END)

            fahrenheit = float(tbFahrenheit.get())
            celsius = (fahrenheit - 32.0) * 5.0 / 9.0
            kelvin = celsius + 273.15

            tbCelsius.insert(0, round(celsius, 2))
            tbKelvin.insert(0, round(kelvin, 2))

        else:
            messagebox.showwarning(
                "Advertencia",
                "Seleccione una temperatura de entrada."
            )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Ingrese un numero valido en el campo habilitado."
        )

def btnLimpiar_Click():
    tbKelvin.delete(0, tk.END)
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)

    tbCelsius.config(state="normal")
    tbFahrenheit.config(state="normal")
    tbKelvin.config(state="normal")
    rbSeleccion.set("")

ventana = tk.Tk()
ventana.title("Actividad 03 - Conversor Temperatura")
ventana.geometry("350x400")
ventana.configure(bg="Pink")

rbSeleccion = tk.StringVar(value="")

tk.Label(ventana, text="Temp. en Celsius:", font=("Segoe UI", 10, "bold")).pack()
tbCelsius = tk.Entry(ventana, width=18, justify="center")
tbCelsius.pack()

tk.Label(ventana, text="Temp. en Fahrenheit:", font=("Segoe UI", 10, "bold")).pack()
tbFahrenheit = tk.Entry(ventana, width=18, justify="center")
tbFahrenheit.pack()

tk.Label(ventana, text="Temp. en Kelvin:", font=("Segoe UI", 10, "bold")).pack()
tbKelvin = tk.Entry(ventana, width=18, justify="center")
tbKelvin.pack()

gb = tk.LabelFrame(ventana, text="Seleccione Temperatura de Entrada:", padx=12, pady=10)
gb.pack()

rbKelvin = tk.Radiobutton(gb, text="Kelvin", value="Kelvin",
                          variable=rbSeleccion, command=radioButton_Selected)
rbKelvin.pack()

rbFahrenheit = tk.Radiobutton(gb, text="Fahrenheit", value="Fahrenheit",
                              variable=rbSeleccion, command=radioButton_Selected)
rbFahrenheit.pack()

rbCelsius = tk.Radiobutton(gb, text="Celsius", value="Celsius",
                           variable=rbSeleccion, command=radioButton_Selected)
rbCelsius.pack()

btnCalculator = tk.Button(ventana, text="Calcular", width=12,
                          bg="#7CFC00", command=btnCalculator_Click)
btnCalculator.pack(pady=5)

btnLimpiar = tk.Button(ventana, text="Limpiar", width=12,
                       bg="#FF3030", fg="white", command=btnLimpiar_Click)
btnLimpiar.pack(pady=5)

ventana.mainloop()