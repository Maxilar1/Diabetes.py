import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

#Se carga el dataset 

df = pd.read_csv('diabetic_data.csv')

# Información general del dataset
print("\n == INFO GENERAL ==")
print(df.info())

# Estadísticas descriptivas de columnas numéricas
print("\n===== DESCRIPTIVE STATS =====")
print(df.describe())

# Conteo de valores faltantes
print("\n===== MISSING VALUES =====")
missing = df.replace("?", np.nan).isna().sum().sort_values(ascending=False)
print(missing.head(20))

# Visualización de missing values
plt.figure(figsize=(10,4))
sns.barplot(x=missing.head(15).index, y=missing.head(15).values)
plt.xticks(rotation=90)
plt.title("Top 15 columnas con valores faltantes")
plt.show()

# Grafico de histograma y Distribucion
num_cols = df_clean.select_dtypes(include=['int64','float64']).columns

plt.figure(figsize=(15,12))
for i, col in enumerate(num_cols[:9], 1): # Muestra las primeras 9
    plt.subplot(3,3,i)
    sns.histplot(df_clean[col], kde=True)
    plt.title(f"Distribución de {col}")

plt.tight_layout()
plt.show()

