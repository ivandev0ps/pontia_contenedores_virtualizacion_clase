import pandas as pd

datos = pd.read_csv("datos.csv")
resumen = (
    datos.groupby("categoria", as_index=False)["unidades"]
    .sum()
    .sort_values("categoria")
)

print("Unidades totales por categor\u00eda:")
for fila in resumen.itertuples(index=False):
    print(f"{fila.categoria}: {fila.unidades}")