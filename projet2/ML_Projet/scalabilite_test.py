import time
import subprocess

def evaluate_performance(input_file, supports=[0.9, 0.8, 0.7]):
    print(f"{'Support':<10} | {'Motifs trouvés':<15} | {'Temps (sec)':<10}")
    print("-" * 45)
    
    for sup in supports:
        start_time = time.time()
        output_file = f"results_sup_{int(sup*100)}.txt"
        
        # Commande SPMF
        cmd = ["java", "-jar", "spmf.jar", "run", "FPGrowth", input_file, output_file, str(sup)]
        
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            end_time = time.time()
            
            # Compter les motifs
            with open(output_file, 'r') as f:
                num_patterns = len(f.readlines())
            
            duration = end_time - start_time
            print(f"{sup*100:<9}% | {num_patterns:<15} | {duration:.3f}s")
            
        except Exception as e:
            print(f"{sup*100}% | ERREUR : {e}")

evaluate_performance("dataset_vscode_CLEAN.txt")