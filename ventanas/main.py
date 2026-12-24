import tkinter as tk

ventanas = tk.Tk()
ventanas.title("Ventana Principal")
ventanas.geometry("800x300")
ventanas.configure(bg="lightblue")

#Funcion abrir calculadora
def abrir_calculadora():
    ventanas.destroy()  # Cierra la ventana principal al abrir la calculadora
    import ventana_calcular


# Esto lo hacemos para crear los botones
botonCalcular = tk.Button(ventanas, text="Calculadora de sueldo", command=abrir_calculadora)
botonMunicipios = tk.Button(ventanas, text="Buscador de municipios", command=lambda: print("Botón 2 presionado"))
botonEstadistica = tk.Button(ventanas, text="Estadistica", command=lambda: print("Botón 3 presionado"))
botonGrafico = tk.Button(ventanas, text="Grafico", command=lambda: print("Botón 4 presionado"))

# Para añadir a la ventana los botones usamos pack (usa disposicion vertical)
botonCalcular.pack(pady=20)
botonMunicipios.pack(pady=20)
botonEstadistica.pack(pady=20)
botonGrafico.pack(pady=20)




ventanas.mainloop()