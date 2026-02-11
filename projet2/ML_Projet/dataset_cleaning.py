def clean_dataset(input_file, output_file, max_item_id=50):
    cleaned_count = 0
    with open(input_file, 'r') as f_in, open(output_file, 'w') as f_out:
        for line in f_in:
            # Extraction des items, on ignore le -1
            items = line.replace('-1', '').strip().split()
            # On ne garde que les items valides (entre 1 et 50)
            valid_items = [i for i in items if i.isdigit() and 1 <= int(i) <= max_item_id]
            
            if valid_items:
                f_out.write(" ".join(valid_items) + " -1\n")
                cleaned_count += 1
    
    print(f"Nettoyage terminé. {cleaned_count} transactions valides sauvegardées.")

# Utilisation
clean_dataset("dataset_mistral.txt", "dataset_vscode_CLEAN.txt")