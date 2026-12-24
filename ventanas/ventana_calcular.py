import tkinter as tk

ventanas = tk.Tk()
ventanas.title("Ventana Calcular")
ventanas.geometry("800x300")
ventanas.configure(bg="lightblue")

# Texto informativo
explicacion=tk.Label(ventanas, text=("Mediante este apartado vas a poder saber en que municipios tienes la posibilidad de alquilar, según el porcentaje de tu sueldo que estas dispuesto a destinar al alquiler"), bg="lightblue", wraplength=750)
explicacion.pack(pady=10)

sueldo = tk.Label(ventanas, text="Ingrese el sueldo (€/mes):", bg="lightblue")
sueldoCuadro = tk.Entry(ventanas)
sueldo.pack(pady=10)
sueldoCuadro.pack(pady=10)

sueldoPorcentaje = tk.Label(ventanas, text="Ingrese el porcentaje dispuesto a pagar (%):", bg="lightblue")
sueldoPorcentajeCuadro = tk.Entry(ventanas)
sueldoPorcentaje.pack(pady=10)
sueldoPorcentajeCuadro.pack(pady=10)

# Funcion para calcular el tope de alquiler
def calcular():
    try:
        valor_sueldo = float(sueldoCuadro.get().replace(",", "."))
        valor_porcentaje = float(sueldoPorcentajeCuadro.get().replace(",", "."))
        tope = valor_sueldo * (valor_porcentaje / 100)
        resultado.config(text=f"Tu tope de alquiler es: {tope:.2f} €/mes")
    except ValueError:
        resultado.config(text="Introduce solo números válidos.")

boton_calcular = tk.Button(ventanas, text="Calcular", command=calcular)
boton_calcular.pack(pady=10)

resultado = tk.Label(ventanas, text="", bg="lightblue")
resultado.pack(pady=5)

ventanas.mainloop()