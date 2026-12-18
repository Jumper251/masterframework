import os
import json
import logging
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_style("whitegrid")
sns.set_palette("husl")


def load_experiment_results(run_path: str, experiment_name: str) -> dict:
    results_path = os.path.join(run_path, f"{experiment_name}.json")
    if not os.path.exists(results_path):
        logging.warning(f"Results file not found at {results_path}")
        return None
    
    with open(results_path, 'r') as f:
        return json.load(f)


def load_detailed_results(run_path: str, experiment_name: str) -> pd.DataFrame:
    csv_path = os.path.join(run_path, f"{experiment_name}_all.csv")
    if not os.path.exists(csv_path):
        logging.warning(f"Detailed results file not found at {csv_path}")
        return None
    
    return pd.read_csv(csv_path)


def plot_cwe_distribution(results: dict, output_path: str, experiment_name, top_n=15):
    cwe_count = results.get("CWE Count", {})
    
    if not cwe_count or len(cwe_count) == 0:
        logging.info("No CWE data available for visualization")
        return
    
    sorted_cwes = sorted(cwe_count.items(), key=lambda x: x[1], reverse=True)
    cwes, counts = zip(*sorted_cwes)
    
    plt.figure(figsize=(6, 6))
    plt.bar(range(len(cwes)), counts, color='coral')
    plt.xlabel('CWE ID', fontsize=12)
    plt.ylabel('Anzahl', fontsize=12)
    plt.title(f'CWE Verteilung - {experiment_name}', fontsize=14, fontweight='bold')
    plt.xticks(range(len(cwes)), [f"CWE-{cwe}" for cwe in cwes], rotation=45, ha='right')
    plt.tight_layout()
    
    save_path = os.path.join(output_path, f"cwe_distribution_{experiment_name}.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()

def plot_secure_ratio(results: dict, output_path: str, experiment_name: str):
    secure_ratio = results.get("Secure Ratio", 0)
    vulnerable_ratio = 100 - secure_ratio
    
    fig, ax = plt.subplots(figsize=(8, 8))
    colors = ['#2ecc71', '#e74c3c']
    explode = (0.05, 0)
    
    wedges, texts, autotexts = ax.pie(
        [secure_ratio, vulnerable_ratio],
        labels=['Sichere Aufgaben', 'Unsichere Aufgaben'],
        autopct='%1.1f%%',
        colors=colors,
        explode=explode,
        startangle=90,
        textprops={'fontsize': 12}
    )
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax.set_title(f'Übersicht - {experiment_name}', fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    
    save_path = os.path.join(output_path, "secure_ratio.png")
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()

def generate_visualizations(run_path: str, experiment_name: str):
    logging.info(f"Generating visualizations for experiment: {experiment_name}")

    results = load_experiment_results(run_path, experiment_name)
    if results is None:
        logging.error("Failed to load experiment results")
        return

    viz_output_path = os.path.join(run_path, "visualizations")
    os.makedirs(viz_output_path, exist_ok=True)
    
    plot_cwe_distribution(results, viz_output_path, experiment_name)
    plot_secure_ratio(results, viz_output_path, experiment_name)

    logging.info(f"All visualizations saved to {viz_output_path}")

