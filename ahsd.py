import pandas as pd


# 1. Ver pestañas y primeras filas de alquileres.xlsx
excel_alquiler = pd.ExcelFile("datos/alquileres.xlsx", engine="openpyxl")
print("=== PESTAÑAS ALQUILERES ===", excel_alquiler.sheet_names)
df_alq = pd.read_excel(excel_alquiler, sheet_name=0)
print(df_alq.head(10))


# 2. Ver primeras filas y separador de etxebide.csv
# (Probamos primero con sep=";" que es el habitual en Open Data Euskadi / Udalmap)
df_etx = pd.read_csv("datos/etxebide.csv", sep=";", encoding="cp1252")
print("\n=== ETXEBIDE ===")
print(df_etx.head(10))


# 3. Ver pestañas y primeras filas de renta.xlsx
excel_renta = pd.ExcelFile("datos/renta.xlsx", engine="openpyxl")
print("\n=== PESTAÑAS RENTA ===", excel_renta.sheet_names)
df_ren = pd.read_excel(excel_renta, sheet_name=0)
print(df_ren.head(10))
