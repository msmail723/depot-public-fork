import matplotlib.pyplot as plt
from collections import Counter

def plot_item_distribution(filename, title):
    items = []
    with open(filename, 'r') as f:
        for line in f:
            parts = line.strip().split()
            # On ignore le -1 et on convertit en int
            items.extend([int(i) for i in parts if i != '-1'])
    
    counts = Counter(items)
    # Trier par ID d'item
    sorted_counts = sorted(counts.items())
    ids, freqs = zip(*sorted_counts)

    plt.figure(figsize=(12, 5))
    plt.bar(ids, freqs, color='skyblue')
    plt.title(title)
    plt.xlabel('ID de l\'item')
    plt.ylabel('Fréquence d\'apparition')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

# Comparez les deux !
plot_item_distribution("dataset_mistral_collab.txt", "Distribution : Version Cloud (Mistral)")
plot_item_distribution("dataset_mistral.txt", "Distribution : Version Locale (Mistral)")