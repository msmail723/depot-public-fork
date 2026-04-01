#!/usr/bin/env python3
"""Compare LLM variants vs classical FIMGenerator.

Usage:
  python compare.py                          # Ollama + mistral (default)
  python compare.py --model llama3           # Ollama + llama3
  python compare.py --backend hf --hf-token hf_xxx  # HuggingFace
"""
import sys, json, time, argparse
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR / "generator"))
sys.path.insert(0, str(Path(__file__).parent))

from generate       import FIMGenerator
from validate       import structural_check, statistical_check
from llm_generator  import run_all

OUT_DIR = BASE_DIR / "results" / "tables"
LLM_DIR = BASE_DIR / "datasets" / "llm"

# Small config — keeps LLM output within token limits
CFG = {
    "num_transactions": 100,
    "num_items":        20,
    "avg_length":       5,
    "density":          0.25,
    "noise_ratio":      0.10,
    "ground_truth": [
        {"itemset": [1, 5, 3],  "target_support": 0.25},
        {"itemset": [7, 2],     "target_support": 0.20},
    ],
}


def _np_clean(obj):
    import numpy as np
    if isinstance(obj, dict):        return {k: _np_clean(v) for k, v in obj.items()}
    if isinstance(obj, list):        return [_np_clean(v) for v in obj]
    if isinstance(obj, np.integer):  return int(obj)
    if isinstance(obj, np.floating): return float(obj)
    if isinstance(obj, np.bool_):    return bool(obj)
    return obj


def run_classical(cfg: dict) -> dict:
    t0  = time.time()
    gen = FIMGenerator(cfg, seed=42)
    txs = gen.generate()
    elapsed = time.time() - t0
    stat  = _np_clean(statistical_check(txs))
    struc = _np_clean(structural_check(txs, cfg))
    return {
        "n_transactions": len(txs),
        "elapsed_s":      round(elapsed, 3),
        "alpha":          stat.get("powerlaw_alpha"),
        "alpha_ok":       stat.get("alpha_in_range_1_5_to_3_0"),
        "r2":             stat.get("powerlaw_r2"),
        "skewness":       stat.get("length_skewness"),
        "right_skewed":   stat.get("length_right_skewed"),
        "avg_length_err": struc.get("avg_length", {}).get("error_pct"),
        "avg_length_ok":  struc.get("avg_length", {}).get("ok"),
    }


def print_table(classical: dict, llm: dict):
    line = "-" * 70
    print(f"\n{'Variant':<12} | {'n_tx':>5} | {'alpha':>6} | {'a_ok':>4} | {'R2':>5} | {'skew':>6} | {'t(s)':>7}")
    print(line)

    def row(name, r):
        if "error" in r:
            return f"{name:<12} | ERREUR: {r['error'][:40]}"
        return (f"{name:<12} | {r.get('n_transactions','?'):>5} | "
                f"{str(r.get('alpha') or '?'):>6} | "
                f"{'Y' if r.get('alpha_ok') else 'N':>4} | "
                f"{str(r.get('r2') or '?'):>5} | "
                f"{str(r.get('skewness') or '?'):>6} | "
                f"{r.get('elapsed_s','?'):>7}")

    print(row("classical", classical))
    print(line)
    for name, r in llm.items():
        print(row(name, r))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--backend",  default="ollama", choices=["ollama", "hf"])
    parser.add_argument("--model",    default="meta-llama/Llama-3.1-8B-Instruct",
                        help="Ollama: mistral/llama3/gemma2 | HF: model path")
    parser.add_argument("--hf-token", default=None, help="HuggingFace token (hf_xxx)")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Backend : {args.backend}  |  Model : {args.model}")
    print("=" * 50)

    print("\n[1/2] Classical Generator...")
    classical = run_classical(CFG)
    print(f"  alpha={classical['alpha']}  skew={classical['skewness']}  t={classical['elapsed_s']}s")

    print("\n[2/2] LLM Variants (4 prompts)...")
    llm_results = run_all(CFG, LLM_DIR,
                          backend=args.backend,
                          model=args.model,
                          token=args.hf_token)

    comparison = {
        "backend":   args.backend,
        "model":     args.model,
        "config":    CFG,
        "classical": classical,
        "llm":       _np_clean(llm_results),
    }
    out = OUT_DIR / "llm_comparison.json"
    out.write_text(json.dumps(comparison, indent=2, default=str))
    print(f"\nSaved -> {out}")

    print_table(classical, llm_results)
    print(f"\nPour générer la figure : python plot_llm.py")
