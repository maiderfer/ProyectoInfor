import tkinter as tk
from comprobar import dic_alquiler

ventanas = tk.Tk()
ventanas.title("Ventana Calcular")
ventanas.geometry("800x600")
ventanas.configure(bg="lightblue")

# Texto informativo
explicacion=tk.Label(ventanas, text=("Mediante este apartado vas a poder saber en que municipios tienes la posibilidad de alquilar, según el porcentaje de tu sueldo que estas dispuesto a destinar al alquiler"), bg="lightblue", wraplength=750)
explicacion.grid(row=1, column=0, columnspan=2,sticky="ew", pady=10) #Con grid elegimos donde queremos que salga el boton

sueldo = tk.Label(ventanas, text="Ingrese el sueldo (€/mes):", bg="lightblue")
sueldoCuadro = tk.Entry(ventanas)
sueldo.grid(row=2, column=0, pady=10)
sueldoCuadro.grid(row=2, column=1, pady=10)

sueldoPorcentaje = tk.Label(ventanas, text="Ingrese el porcentaje dispuesto a pagar (%):", bg="lightblue")
sueldoPorcentajeCuadro = tk.Entry(ventanas)
sueldoPorcentaje.grid(row=3, column=0, pady=10)
sueldoPorcentajeCuadro.grid(row=3, column=1, pady=10)

#Boton volver
def volverInicio():
    ventanas.destroy()  # Cierra la ventana de calcular al volver al inicio
    import main  # Importa el archivo main.py para abrir la ventana principal
    
boton_volver = tk.Button(ventanas, text="Volver", command=volverInicio)
boton_volver.grid(row=0, column=0, sticky="nw", padx=10, pady=10)
    
# Funcion para calcular el tope de alquiler
def calcular():
    try:
        valor_sueldo = float(sueldoCuadro.get().replace(",", "."))
        valor_porcentaje = float(sueldoPorcentajeCuadro.get().replace(",", "."))
        tope = valor_sueldo * (valor_porcentaje / 100)
        resultado.config(text=f"Tu tope de alquiler es: {tope:.2f} €/mes")
    except ValueError:
        resultado.config(text="Introduce solo números válidos.")
    filtrar_municipios(tope)

boton_calcular = tk.Button(ventanas, text="Calcular", command=calcular)
boton_calcular.grid(row=4, column=1, pady=10)

resultado = tk.Label(ventanas, text="", bg="lightblue")
resultado.grid(row=5, column=0, columnspan=2, pady=5)

# Filtrar municipios según el tope de alquiler
def filtrar_municipios(tope):
    disponibles = []
    for municipio, datos in dic_alquiler.items(): #Ponemos municipio, datos porque tenemos dos valores queremos guardar
        precio = datos["precio"]
        if precio <= tope:
            disponibles.append(f"{municipio} ({precio} €/mes)")
    #Como el excel de alquieres tiene 20 filas no vamos a filtrarlo para que sean 20 o menos porque ya lo cumple
    if len(disponibles) > 0:
        texto = "Municipios disponibles:\n"
        texto = texto + "\n".join(disponibles)
    else:
        texto = "No hay municipios por debajo de ese precio."

    resultado.config(text=texto)
ventanas.mainloop()