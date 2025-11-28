# Image de base légère
FROM python:3.9-slim

# Variables d'environnement pour Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 1. Installation des dépendances système (Chromium pour Selenium)
RUN apt-get update && apt-get install -y --no-install-recommends \
    chromium \
    chromium-driver \
    wget \
    curl \
    unzip \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

# 2. Définir le dossier de travail
WORKDIR /app

# 3. Copie et installation des requirements Python
COPY requirements.txt .
RUN pip install -r requirements.txt

# 4. Copie du reste du code
COPY . .

# 5. Exposition du port
EXPOSE 5000

# 6. Lancement de l'application
CMD ["python", "app.py"]
