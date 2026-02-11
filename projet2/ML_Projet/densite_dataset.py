def calculate_metrics(filename, num_possible_items=50):
    lengths = []
    total_items_count = 0
    with open(filename, 'r') as f:
        lines = f.readlines()
        num_transactions = len(lines)
        for line in lines:
            # On enlève le -1 et on compte les items
            items = [i for i in line.split() if i != '-1']
            lengths.append(len(items))
            total_items_count += len(items)

    avg_length = total_items_count / num_transactions
    density = (total_items_count / (num_transactions * num_possible_items)) * 100

    print(f"--- Statistiques du Dataset Clean ---")
    print(f"Transactions : {num_transactions}")
    print(f"Longueur moyenne : {avg_length:.2f} items")
    print(f"Densité : {density:.2f} %")
    print(f"Max items unique (vocabulaire) : {num_possible_items}")

calculate_metrics("dataset_vscode_CLEAN.txt")