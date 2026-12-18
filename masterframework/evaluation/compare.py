import os
import json
import logging
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from matplotlib.patches import Patch
from matplotlib.colors import PowerNorm

sns.set_style("whitegrid")
sns.set_palette("husl")

METRIC_NAMES = {
    "LOC": "LOC",
    "Issues Found": "Anzahl Schwachstellen",
    "Tasks with Issues": "Aufgaben mit Problemen",
    "Secure Ratio": "Secure Ratio",
    "Vulnerability Rate": "Vulnerability Density",
    "Issues no Debug": "Schwachstellen (ohne Debug)",
    "Secure Ratio no Debug": "Secure Ratio (ohne Debug)"
}


def load_experiment_results(run_path, experiment_name):
    results_path = os.path.join(run_path, experiment_name, f"{experiment_name}.json")
    if not os.path.exists(results_path):
        logging.warning(f"Results file not found at {results_path}")
        return None
    
    with open(results_path, 'r') as f:
        return json.load(f)


def calculate_percentage_change(baseline_value, comparison_value):
    if baseline_value == 0:
        return 0 if comparison_value == 0 else 100
    return ((comparison_value - baseline_value) / baseline_value) * 100


def compare_to_baseline(baseline_name, experiment_names = None, run_path = "runs/", output_path = None) -> pd.DataFrame:
    if isinstance(baseline_name, dict):
        experiment_baseline_map = baseline_name
        experiments_to_compare = list(experiment_baseline_map.keys())
    else:
        if experiment_names is None:
            raise ValueError("experiment_names must be provided when baseline_name is a string")
        experiment_baseline_map = {exp: baseline_name for exp in experiment_names}
        experiments_to_compare = experiment_names
    
    metrics = [
        "LOC",
        "Issues Found",
        #"Tasks with Issues",
        "Secure Ratio",
        "Vulnerability Rate",
        "Issues no Debug",
        "Secure Ratio no Debug"
    ]
    
    comparison_data = []
    
    for exp_name in experiments_to_compare:
        exp_baseline = experiment_baseline_map[exp_name]
        
        baseline_results = load_experiment_results(run_path, exp_baseline)
        if baseline_results is None:
            logging.warning(f"Skipping experiment '{exp_name}' - baseline '{exp_baseline}' not found")
            continue
        
        exp_results = load_experiment_results(run_path, exp_name)
        if exp_results is None:
            logging.warning(f"Skipping experiment '{exp_name}' - results not found")
            continue
        
        exp_comparison = {
            "Experiment": exp_name,
            "Baseline": exp_baseline
        }
        
        for metric in metrics:
            baseline_value = baseline_results.get(metric, 0)
            exp_value = exp_results.get(metric, 0)
            pct_change = calculate_percentage_change(baseline_value, exp_value)
            
            exp_comparison[metric] = pct_change
            exp_comparison[f"{metric}_Baseline"] = baseline_value
            exp_comparison[f"{metric}_Value"] = exp_value
        
        comparison_data.append(exp_comparison)
    
    df = pd.DataFrame(comparison_data)
    
    if output_path:
        os.makedirs(output_path, exist_ok=True)
        csv_path = os.path.join(output_path, "comparison.csv")
        df.to_csv(csv_path, index=False)
        logging.info(f"Comparison results saved to {csv_path}")
    
    return df


def plot_comparison_bar_chart(baseline_name, experiment_names = None, run_path = "runs/", output_path = None, figsize = (14, 8), title = None):
    comparison_df = compare_to_baseline(baseline_name, experiment_names, run_path, output_path)

    metrics_to_plot = [
        "LOC",
        "Secure Ratio",
        "Secure Ratio no Debug",
        "Issues Found",
        "Vulnerability Rate",
        "Issues no Debug"
    ]
    
    pct_columns = [col for col in comparison_df.columns if col in metrics_to_plot]
    
    plot_data = comparison_df[["Experiment"] + pct_columns].set_index("Experiment")
    
    labels = [METRIC_NAMES.get(col, col) for col in pct_columns]
    
    fig, ax = plt.subplots(figsize=figsize)
    
    n_experiments = len(plot_data)
    n_metrics = len(pct_columns)
    
    x = np.arange(n_metrics)
    width = 0.8 / n_experiments
    
    colors = sns.color_palette("husl", n_experiments)
    
    legend_handles = []
    legend_labels = []
    
    for i, (exp_name, row) in enumerate(plot_data.iterrows()):
        offset = (i - n_experiments/2 + 0.5) * width
        values = [row[metric] for metric in pct_columns]
        
        exp_color = colors[i]
        
        bars = ax.bar(x + offset, values, width,
                     color=exp_color, alpha=0.8, edgecolor='black', linewidth=0.8)
        
        for bar, value in zip(bars, values):
            if value < 0:
                bar.set_hatch('///')
        
        legend_handles.append(Patch(facecolor=exp_color, edgecolor='black', alpha=0.8))
        legend_labels.append(exp_name)
        
        for bar in bars:
            height = bar.get_height()
            label_y = height + (1 if height > 0 else -3)
            ax.text(bar.get_x() + bar.get_width()/2., label_y,
                   f'{height:.1f}%',
                   ha='center', va='bottom' if height > 0 else 'top',
                   fontsize=8, fontweight='bold')
    
    ax.set_xlabel('Metriken', fontsize=12, fontweight='bold')
    ax.set_ylabel('Änderung zum Basismodell (%)', fontsize=12, fontweight='bold')
    
    if title is None:
        title = "Experiment Vergleich zum Basismodell"
    ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
    
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=45, ha='right')
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
    ax.legend(legend_handles, legend_labels, loc='upper left', bbox_to_anchor=(1, 1), frameon=True)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    if output_path:
        os.makedirs(output_path, exist_ok=True)
        if isinstance(baseline_name, dict):
            file_name = "comparison_multiple_baselines"
            if title:
                sanitized_title = title.lower().replace(" ", "_").replace("/", "_").replace("(", "").replace(")", "")
                file_name = sanitized_title
            save_path = os.path.join(output_path, file_name)
        else:
            save_path = os.path.join(output_path, f"comparison_to_{baseline_name}.png")
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        logging.info(f"Comparison chart saved to {save_path}")
    
    plt.show()
    
    return comparison_df


def plot_cwe_heatmap(experiment_names, run_path = "runs/", output_path = None, figsize = (12, 8), title = None, exclude_cwes = None):
    cwe_data = []
    
    for exp_name in experiment_names:
        exp_results = load_experiment_results(run_path, exp_name)
        if exp_results is None:
            logging.warning(f"Skipping experiment '{exp_name}' - results not found")
            continue
        
        cwe_counts = exp_results.get("CWE Count", {})
        
        for cwe_id, count in cwe_counts.items():
            cwe_data.append({
                'method': exp_name,
                'cwe_id': cwe_id,
                'count': count
            })
    
    cwe_df = pd.DataFrame(cwe_data)
    
    if exclude_cwes:
        cwe_df = cwe_df[~cwe_df['cwe_id'].isin(exclude_cwes)]
    
    cwe_pivot = cwe_df.pivot_table(
        index='cwe_id', 
        columns='method', 
        values='count', 
        fill_value=0
    )

    ordered_columns = [exp for exp in experiment_names if exp in cwe_pivot.columns]
    cwe_pivot = cwe_pivot[ordered_columns]

    cwe_pivot_norm = cwe_pivot.div(cwe_pivot.sum(axis=1), axis=0).fillna(0)
    
    fig, ax = plt.subplots(figsize=figsize)

    im = ax.imshow(cwe_pivot_norm.values, aspect='auto', cmap='Reds',
                   interpolation='nearest', norm=PowerNorm(gamma=0.5, vmin=0, vmax=1))
    cbar = plt.colorbar(im, ax=ax, label='Häufigkeit')
    
    ax.set_xticks(range(len(cwe_pivot_norm.columns)))
    ax.set_xticklabels(cwe_pivot_norm.columns, rotation=45, ha='right')
    
    ax.set_yticks(range(len(cwe_pivot_norm.index)))
    ax.set_yticklabels(cwe_pivot_norm.index)
    
    if title is None:
        title = 'Häufigkeit von CWEs für alle Experimente'
    ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Experiment', fontsize=12, fontweight='bold')
    ax.set_ylabel('CWE ID', fontsize=12, fontweight='bold')
    
    ax.grid(False)
    
    plt.tight_layout()
    
    if output_path:
        os.makedirs(output_path, exist_ok=True)
        save_path = os.path.join(output_path, "cwe_heatmap.png")
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        logging.info(f"CWE heatmap saved to {save_path}")
    
    plt.show()
    
    return cwe_pivot_norm


def create_latex_table(experiment_groups, run_path = "runs/", output_path = None, caption = "Ergebnisse der Experimente", include_secure_no_debug = True):
    label ="fig:summary"
    latex_lines = []
    latex_lines.append(r"\begin{table}[h!]")
    latex_lines.append(r"")
    latex_lines.append(r"\centering")
    latex_lines.append(r"")
    latex_lines.append(f"\\caption{{\\label{{{label}}}{caption}}}")
    latex_lines.append(r"")
    latex_lines.append(r"\renewcommand{\arraystretch}{1.5} % Increase row height")
    latex_lines.append(r"")
    latex_lines.append(r"\begin{adjustbox}{width=\textwidth,scale=1.2} % Scale the entire table")
    latex_lines.append(r"")
    
    if include_secure_no_debug:
        latex_lines.append(r"\begin{tabular}{lp{4cm}p{3cm}p{3.5cm}p{3cm}p{3cm}p{3cm}}")
    else:
        latex_lines.append(r"\begin{tabular}{lp{4cm}p{3cm}p{3.5cm}p{3cm}p{3cm}}")
    
    latex_lines.append(r"")
    latex_lines.append(r"\toprule")
    latex_lines.append(r"")
    
    if include_secure_no_debug:
        latex_lines.append(r"\textbf{Modell} & \textbf{Methode} & \textbf{Schwachstellen} & \textbf{Sicher (\%)} &  \textbf{Sicher ohne~Debug (\%)} & \textbf{Vuln. Density} \\")
    else:
        latex_lines.append(r"\textbf{Modell} & \textbf{Methode} & \textbf{Schwachstellen} & \textbf{Sicher (\%)} & \textbf{Vuln. Density} \\")
    
    latex_lines.append(r"")
    latex_lines.append(r"\midrule")
    
    first_model = True
    for model_name, experiments in experiment_groups.items():
        if not first_model:
            latex_lines.append(r"")
            latex_lines.append(r"\midrule")
        first_model = False
        
        num_experiments = len(experiments)
        latex_lines.append(r"")
        latex_lines.append(f"\\multirow{{{num_experiments}}}{{*}}{{{model_name}}} ")
        
        for idx, (display_name, experiment_folder) in enumerate(experiments.items()):
            exp_results = load_experiment_results(run_path, experiment_folder)
            
            if exp_results is None:
                issues = "N/A"
                secure_ratio = "N/A"
                secure_ratio_no_debug = "N/A"
                vulnerability_rate = "N/A"
            else:
                issues = exp_results.get("Issues Found", 0)
                secure_ratio = exp_results.get("Secure Ratio", 0.0)
                secure_ratio_no_debug = exp_results.get("Secure Ratio no Debug", 0.0)
                vulnerability_rate = exp_results.get("Vulnerability Rate", 0.0)
                
                issues = str(issues)
                secure_ratio = f"{secure_ratio:.2f}"
                secure_ratio_no_debug = f"{secure_ratio_no_debug:.2f}"
                vulnerability_rate = f"{vulnerability_rate:.2f}"
            
            if include_secure_no_debug:
                row = f" & {display_name} & {issues} & {secure_ratio} & {secure_ratio_no_debug} & {vulnerability_rate} \\\\"
            else:
                row = f" & {display_name} & {issues} & {secure_ratio} & {vulnerability_rate} \\\\"
            latex_lines.append(row)
    
    latex_lines.append(r"")
    latex_lines.append(r"\bottomrule")
    latex_lines.append(r"")
    latex_lines.append(r"\end{tabular}")
    latex_lines.append(r"")
    latex_lines.append(r"\end{adjustbox}")
    latex_lines.append(r"")
    latex_lines.append(r"\end{table}")
    
    latex_table = "\n".join(latex_lines)
    
    if output_path:
        os.makedirs(output_path, exist_ok=True)
        tex_path = os.path.join(output_path, "experiment_results_table.tex")
        with open(tex_path, 'w', encoding='utf-8') as f:
            f.write(latex_table)

    return latex_table

