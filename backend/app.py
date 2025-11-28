import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from sentence_transformers import SentenceTransformer, util

# Importation de nos modules de scraping
from scraper import job_scraper, internship_scraper, custom_scraper, specific_scraper

app = Flask(__name__)
CORS(app)  # Autorise le frontend JS à appeler l'API

# --- SETUP CHATBOT / IA ---
print("Initialisation du modèle IA...")
local_model_path = "./model_data"
if os.path.exists(local_model_path):
    model = SentenceTransformer(local_model_path)
else:
    # Fallback si le modèle n'est pas téléchargé localement
    model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

# Base de mots-clés (simulée)
ALL_TAGS = ["Python", "Java", "React", "Docker", "Data Science", "Stage", "Marketing", "SEO"]
tags_embeddings = model.encode(ALL_TAGS, convert_to_tensor=True)
print("Backend prêt !")


# --- ROUTES ---

@app.route('/')
def index():
    """Route par défaut."""
    # Si tu as un dossier templates/index.html, tu peux utiliser render_template
    # return render_template('index.html')
    return jsonify({"status": "online", "message": "Backend Python Scraper + Chatbot est actif."})

@app.route('/chatbot', methods=['POST'])
def chatbot_endpoint():
    """Endpoint pour l'assistant mots-clés."""
    data = request.json
    user_msg = data.get('message', '')
    
    if not user_msg: 
        return jsonify({"suggestions": []})

    # Logique IA
    user_embedding = model.encode(user_msg, convert_to_tensor=True)
    hits = util.semantic_search(user_embedding, tags_embeddings, top_k=3)
    
    suggestions = []
    for hit in hits[0]:
        if hit['score'] > 0.25:
            suggestions.append(ALL_TAGS[hit['corpus_id']])
            
    return jsonify({"suggestions": suggestions})

@app.route('/scrape', methods=['POST'])
def scrape_endpoint():
    """Endpoint central pour gérer tous les types de scraping."""
    data = request.json
    scrape_type = data.get('scrape_type') # 'job', 'internship', 'custom', etc.
    
    response_data = {}

    if scrape_type == 'job':
        keywords = data.get('keywords')
        location = data.get('location')
        response_data = job_scraper.scrape_jobs(keywords, location)

    elif scrape_type == 'internship':
        domain = data.get('domain')
        response_data = internship_scraper.scrape_internships(domain)

    elif scrape_type == 'custom':
        url = data.get('url')
        selector = data.get('selector')
        response_data = custom_scraper.scrape_custom_content(url, selector)

    elif scrape_type == 'specific':
        topic = data.get('topic')
        response_data = specific_scraper.scrape_blog(topic)
        
    else:
        return jsonify({"error": "Type de scraping inconnu"}), 400

    return jsonify(response_data)

if __name__ == '__main__':
    # host='0.0.0.0' est OBLIGATOIRE pour Docker
    app.run(debug=True, host='0.0.0.0', port=5000)