import requests
import json

# Configuration Ollama
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

def generate_local_transactions(batch_size=50):
    prompt = f"""
    [INST] Tu es un générateur de données transactionnelles. 
    Génère une liste de {batch_size} transactions d'achat.
    Règles :
    - Utilise des IDs d'items entre 1 et 50.
    - Format : une transaction par ligne, items séparés par des espaces.
    - Ne réponds QUE par les chiffres. Pas de texte.
    - Crée des corrélations (ex: l'item 5 et 10 apparaissent souvent ensemble). [/INST]
    """
    
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        return response.json()['response'].strip()
    except Exception as e:
        print(f"Erreur avec Ollama: {e}")
        return ""

def format_for_spmf(raw_text, output_file="dataset_mistral.txt"):
    """Nettoie et convertit au format SPMF (item1 item2 -1)"""
    lines = raw_text.strip().split('\n')
    with open(output_file, "a") as f:
        for line in lines:
            # On ne garde que les caractères numériques et les espaces
            clean_line = "".join(c if c.isdigit() or c.isspace() else "" for c in line)
            items = clean_line.split()
            if items:
                f.write(" ".join(items) + " -1\n")

# --- Boucle de génération ---
n_iterations = 10 # 10 fois 50 transactions = 500 transactions
print(f"Lancement de la génération sur {MODEL_NAME}...")

for i in range(n_iterations):
    print(f"Batch {i+1}/{n_iterations}...")
    data = generate_local_transactions(50)
    format_for_spmf(data)

print("Terminé ! Fichier 'dataset_mistral.txt' généré.")