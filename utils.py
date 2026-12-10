import ast
import pandas as pd

COLUMNAS_NUT = ["calorias", "grasa_total", "azucar", "sodio",
                "proteina", "grasa_saturada", "carbohidratos"]

def leer_lista(texto):
    """Convierte un texto como "['a', 'b']" en una lista real de Python."""
    try:
        return ast.literal_eval(texto)
    except (ValueError, SyntaxError):
        return []

def cargar_recetas(ruta="data/RAW_recipes.csv"):
    """Carga las recetas con tags, ingredientes y nutrición ya convertidos."""
    df = pd.read_csv(ruta)
    df["tags"] = df["tags"].apply(leer_lista)
    df["ingredients"] = df["ingredients"].apply(leer_lista)

    # nutrition viene como texto de lista; la separamos en siete columnas
    nut = df["nutrition"].apply(leer_lista)
    nut_df = pd.DataFrame(nut.tolist(), columns=COLUMNAS_NUT, index=df.index)
    df = pd.concat([df.drop(columns="nutrition"), nut_df], axis=1)
    return df