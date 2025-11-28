# download_model.py
from sentence_transformers import SentenceTransformer
import os

# On définit où on veut sauvegarder le modèle (dans le dossier backend)
path = './backend/model_data'

print(f"Téléchargement du modèle vers {path}...")
# Cela va utiliser ta connexion direct (pas celle de Docker)
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
model.save(path)
print("Terminé ! Tu peux maintenant lancer Docker.")
