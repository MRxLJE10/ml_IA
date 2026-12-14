# ¿Qué hay en la olla? · Olla Inteligente

Proyecto de Machine Learning sobre 227.560 recetas de Food.com: clasificador de postres con árboles de decisión, perfiles de recetas con K-means y recomendador de ingredientes con reglas de asociación.

**Grupo:** Juan Sebastián Pérez · Miguel Ángel Uribe · Víctor Manuel Murillo Goyes

## Entregables

| Archivo | Contenido |
|---|---|
| `proyecto_olla_inteligente.ipynb` | **Notebook final**: Partes 0, 1, 2 y 3 en orden, con los dos retos opcionales |
| `informe.tex` + `figuras/` | Informe ejecutivo (máximo 6 páginas) para compilar en Overleaf |
| `01_preparacion.ipynb` | Parte 0 (limpieza y exploración) y Parte 2 (K-means), versión de trabajo |
| `02_arboles.ipynb` | Parte 1 (árboles de decisión) y reto de cocinas, versión de trabajo |
| `03_reglas.ipynb` | Parte 3 (reglas de asociación y recomendador) y reto por cocina, versión de trabajo |
| `utils.py` | Lectura de `RAW_recipes.csv` con las listas convertidas |

## Cómo ejecutar

1. Crear el entorno e instalar dependencias:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Descargar de Kaggle ([Food.com Recipes and Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions)) los archivos `RAW_recipes.csv` y `RAW_interactions.csv` y ponerlos en `data/`. La carpeta `data/` está en `.gitignore`: los datos no se suben al repositorio.
3. Abrir `proyecto_olla_inteligente.ipynb` desde la raíz del repositorio y ejecutar **Restart & Run All**. La Parte 0 crea `data/recetas_limpias.pkl`, que las demás partes leen. La ejecución completa tarda unos 25 a 35 minutos; la celda más lenta es la búsqueda en cuadrícula de la Parte 1.

Si ya se tiene `data/recetas_limpias.pkl`, las Partes 1, 2 y 3 pueden ejecutarse por separado, porque cada una vuelve a leer ese archivo.

## Demo del recomendador

En la Parte 3, la celda **«Celda para la demo en vivo»** recibe la lista del profesor en `lista_demo`, avisa si algún nombre no está en el vocabulario de Food.com (por ejemplo `tomato` → `tomatoes`) y muestra las cinco sugerencias de `recomendar(ingredientes, reglas, n=5)` con su puntaje.
