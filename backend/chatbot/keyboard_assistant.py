from flask import Flask, request, jsonify
from flask_cors import CORS
from sentence_transformers import SentenceTransformer, util

app = Flask(__name__)
CORS(app)  # Important : Autorise le JS à parler au Python

# --- CHARGEMENT DU MODÈLE (Se fait une seule fois au démarrage) ---
print("Chargement du modèle IA... (ça peut prendre quelques secondes)")
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

# Tes mots-clés de référence (Base de connaissance)
ALL_TAGS = [
    "Développeur Full-stack", "Python", "JavaScript", "React", 
    "Marketing Digital", "SEO", "Communication", "Data Analyst", 
    "Stage de fin d'études", "Alternance", "Gestion de projet"
]
# On pré-calcule les vecteurs des tags pour que ça aille super vite ensuite
tags_embeddings = model.encode(ALL_TAGS, convert_to_tensor=True)
print("Modèle prêt !")

@app.route('/api/keywords', methods=['POST'])
def get_keywords():
    data = request.json
    user_subject = data.get('message', '')

    if not user_subject:
        return jsonify({"suggestions": []})

    # 1. Convertir le message utilisateur en vecteurs
    subject_embedding = model.encode(user_subject, convert_to_tensor=True)
    
    # 2. Recherche sémantique (les 3 meilleurs résultats)
    hits = util.semantic_search(subject_embedding, tags_embeddings, top_k=3)
    
    # 3. Récupérer les mots correspondants
    suggestions = []
    for hit in hits[0]:
        # Si le score de pertinence est > 0.3 (pour éviter les trucs hors sujet)
        if hit['score'] > 0.3:
            suggestions.append(ALL_TAGS[hit['corpus_id']])

    return jsonify({"suggestions": suggestions})

if __name__ == '__main__':
    # Lance le serveur sur le port 5000
    app.run(debug=True, host='0.0.0.0', port=5000)