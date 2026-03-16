# Dockerfile pour projet Machine Learning - M1 ISD
FROM python:3.11-slim

# Définir le répertoire de travail
WORKDIR /app

# Installer les dépendances système
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copier les fichiers de requirements (si existant)
COPY requirements.txt* ./

# Installer les dépendances Python
RUN pip install --no-cache-dir --upgrade pip && \
    if [ -f requirements.txt ]; then pip install --no-cache-dir -r requirements.txt; fi

# Installer les packages ML/LLM courants
RUN pip install --no-cache-dir \
    groq \
    pandas \
    numpy \
    matplotlib \
    scikit-learn \
    jupyter

# Copier le code source
COPY . .

# Exposer le port pour Jupyter (optionnel)
EXPOSE 8888

# Commande par défaut
CMD ["python", "--version"]
