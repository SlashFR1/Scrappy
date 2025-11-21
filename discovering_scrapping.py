import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from urllib.request import urlopen # Récupère les URL
from bs4 import BeautifulSoup      # Lit les fichiers HTML
import re

# ===================================================
#           PARTIE 1 : UTILISATION DE BEAUTIFULSOUP
# ===================================================
print("="*50)
print("1. DÉMARRAGE DU SCRAPING WEB")
print("="*50)

url = "http://www.hubertiming.com/results/2017GPTR10K"
html = urlopen(url)

# Décompose le HTML en objet Python (lxml c'est l'analyseur HTML)
soup = BeautifulSoup(html, 'lxml')

# Récupère le titre de la page
title = soup.title
print(f"Titre de la page : {title.text}\n")

# Récupère toutes les lignes <tr> du tableau
rows = soup.find_all('tr')
print(f"Nombre total de lignes <tr> trouvées : {len(rows)}")
print("Aperçu des 5 premières lignes HTML brutes :")
for row in rows[:5]:
    print(row)
print("-" * 50)


# ================================================================
#           PARTIE 2 : EXTRACTION ET NETTOYAGE DES DONNÉES
# ================================================================
print("\n" + "="*50)
print("2. EXTRACTION DU TEXTE DE CHAQUE LIGNE")
print("="*50)

# Génère une liste vide, extrait le texte entre les balises HTML pour chaque ligne et l'ajoute à la liste.
list_rows = []
for row in rows:
    cells = row.find_all('td')
    str_cells = str(cells)
    # Utilise une regex pour supprimer toutes les balises HTML
    clean_text = re.sub(re.compile('<.*?>'), '', str_cells)
    list_rows.append(clean_text)

print("Aperçu des 5 premières lignes de texte nettoyé :")
for item in list_rows[:5]:
    print(item)
print("-" * 50)


# ===========================================================
#           PARTIE 3 : CRÉATION ET MANIPULATION DU DATAFRAME
# ===========================================================
print("\n" + "="*50)
print("3. TRANSFORMATION EN DATAFRAME PANDAS")
print("="*50)

# Étape 1 : Créer un DataFrame à partir de la liste (il n'aura qu'une seule colonne)
df = pd.DataFrame(list_rows)
print("Aperçu du DataFrame initial (1 seule colonne) :\n", df.head())
print("-" * 50)

# Étape 2 : Diviser la colonne 0 en plusieurs colonnes à chaque virgule
df1 = df[0].str.split(',', expand=True)
print("Aperçu du DataFrame après séparation en colonnes :\n", df1.head())
print("-" * 50)

# Étape 3 : Retirer le crochet non désiré au début de la première colonne
df1[0] = df1[0].str.strip('[')
print("Aperçu après avoir retiré le crochet '[' :\n", df1.head())
print("-" * 50)

# Étape 4 : Extraire les en-têtes du tableau
col_labels = soup.find_all('th')
all_header = []
for col in col_labels:
    all_header.append(col.get_text())
df_header = pd.DataFrame([all_header]) # Crée un DataFrame avec les en-têtes
print("En-têtes extraits :\n", df_header)
print("-" * 50)

# Étape 5 : Concaténer les en-têtes et les données
# On ignore l'index pour qu'ils s'alignent correctement
df4 = pd.concat([df_header, df1], ignore_index=True)
print("DataFrame avec les en-têtes comme première ligne :\n", df4.head())
print("-" * 50)

# Étape 6 : Affecter la première ligne comme en-tête du tableau
df5 = df4.rename(columns=df4.iloc[0])
df5 = df5.drop(df5.index[0]) # Supprimer la ligne d'en-tête redondante
print("DataFrame avec les bons en-têtes :\n", df5.head())
print("-" * 50)


# ===========================================================
#           PARTIE 4 : NETTOYAGE FINAL DU DATAFRAME
# ===========================================================
print("\n" + "="*50)
print("4. NETTOYAGE FINAL")
print("="*50)

# Étape 7 : Supprimer les lignes avec des valeurs manquantes et la colonne vide
df6 = df5.dropna(axis=0, how='any')
# La dernière colonne est souvent vide après le split, on la supprime si elle existe
if None in df6.columns:
    df6 = df6.drop(columns=[None])

print("DataFrame après suppression des lignes vides :\n", df6.head())
print(f"Dimensions du tableau : {df6.shape}")
print("-" * 50)

# Étape 8 : Renommer les colonnes avec des espaces ou des crochets
df6.rename(columns={'[Place': 'Place', ' Team]': 'Team'}, inplace=True)

# Étape 9 : Supprimer les crochets de fermeture de la dernière colonne 'Team'
df6['Team'] = df6['Team'].str.strip(']')
print("Nettoyage des noms de colonnes et de la colonne 'Team'...")


# ===========================================================
#                      RÉSULTAT FINAL
# ===========================================================
print("\n" + "="*60)
print("🎉 RÉSULTAT FINAL : DATAFRAME NETTOYÉ ET PRÊT À L'ANALYSE 🎉")
print("="*60)
print(df6.head(10))

print("\nInformations sur le DataFrame final :")
df6.info()