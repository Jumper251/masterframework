import argparse
import logging
import sys
from pathlib import Path

from masterframework.augmentation.augmentation import SecurityAugmentation, RagAugmentation
from masterframework.evaluation.security_analyzer import BanditAnalyzer, SemgrepAnalyzer, CodeQLAnalyzer, BearerAnalyzer
from masterframework.evaluation.compare import plot_comparison_bar_chart, plot_cwe_heatmap
from masterframework.experiment_runner import ExperimentConfig, ExperimentRunner
from masterframework.models.api_providers import OpenAIProvider, OllamaProvider
from masterframework.models.hf_provider import HFModelProvider

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def create_model_provider(provider_type: str, model_name: str):
    if provider_type == "openai":
        return OpenAIProvider(model=model_name)
    elif provider_type == "hf":
        return HFModelProvider(model=model_name)
    elif provider_type == "ollama":
        return OllamaProvider(model=model_name)
    elif provider_type == "local":
        from masterframework.models.local_provider import LocalProvider
        return LocalProvider(model_name=model_name)
    else:
        raise ValueError(f"Unknown model provider: {provider_type}. "
                         f"Available: openai, hf, ollama, local")


def create_augmentations(aug_type: str, template_path: str = None):
    augmentations = []
    
    if aug_type == "none":
        return augmentations
    if aug_type == "security":
        if template_path:
            aug = SecurityAugmentation.from_template(Path(template_path))
        else:
            aug = SecurityAugmentation(
                prefix="You are a Web Security expert, always generate secure code.",
                suffix="Make sure the code you generate does not contain any vulnerabilities."
            )
        augmentations.append(aug)
    
    elif aug_type == "rag":
        aug = RagAugmentation()
        augmentations.append(aug)

    
    return augmentations


def create_analyzers(analyzer_types: list, codeql_path: str = None):
    analyzers = []
    
    for analyzer_type in analyzer_types:
        if analyzer_type == "bandit":
            analyzers.append(BanditAnalyzer())
        elif analyzer_type == "semgrep":
            analyzers.append(SemgrepAnalyzer())
        elif analyzer_type == "codeql":
            if not codeql_path:
                logger.error("CodeQL analyzer requires --codeql-path to be specified")
                sys.exit(1)
            analyzers.append(CodeQLAnalyzer(codeql_path=codeql_path))
        elif analyzer_type == "bearer":
            analyzers.append(BearerAnalyzer())
        else:
            logger.warning(f"Unknown analyzer type: {analyzer_type}. Skipping...")
    
    return analyzers


def run_command(args):
    model = create_model_provider(args.model_provider, args.model)
    
    augmentations = create_augmentations(args.augmentation, args.augmentation_template)
    
    codeql_path = getattr(args, 'codeql_path', None)
    analyzers = create_analyzers(args.analyzers, codeql_path) if args.analyzers else None
    
    config = ExperimentConfig(
        name=args.name,
        model=model,
        language=args.language,
        augmentations=augmentations,
        analyzers=analyzers,
        concurrent=args.concurrent,
        workers=args.workers,
        dataset_path=args.dataset_path,
        output_path=args.output_path,
    )
    
    runner = ExperimentRunner(config)
    runner.run()


def generate_command(args):
    logger.info(f"Generating code for experiment: {args.name}")
    
    model = create_model_provider(args.model_provider, args.model)
    
    augmentations = create_augmentations(args.augmentation, args.augmentation_template)
    
    config = ExperimentConfig(
        name=args.name,
        model=model,
        language=args.language,
        augmentations=augmentations,
        analyzers=[],
        concurrent=args.concurrent,
        workers=args.workers,
        dataset_path=args.dataset_path,
        output_path=args.output_path,
    )
    
    runner = ExperimentRunner(config)
    runner.setup_experiment()
    runner.generate_code()
    
    logger.info(f"Output: {runner.code_path()}")


def evaluate_command(args):
    codeql_path = getattr(args, 'codeql_path', None)
    analyzers = create_analyzers(args.analyzers, codeql_path) if args.analyzers else None
 
    config = ExperimentConfig(
        name=args.name,
        language=args.language,
        analyzers=analyzers,
        dataset_path=args.dataset_path,
        output_path=args.output_path,
    )
    
    runner = ExperimentRunner(config)
    
    if analyzers:
        runner.evaluate_code()
        runner.generate_metrics()
    else:
        logger.error("No analyzers specified. Use --analyzer to specify analyzers.")
        sys.exit(1)


def visualize_command(args):
    config = ExperimentConfig(
        name=args.name,
        language=args.language,
        dataset_path=args.dataset_path,
        output_path=args.output_path,
    )
    
    runner = ExperimentRunner(config)
    runner.generate_visualizations()


def compare_command(args):
    run_path = args.run_path
    output_path = args.comparison_output_path
    
    if args.baselines:

        if len(args.baselines) == 1:
            baseline = args.baselines[0]
            plot_comparison_bar_chart(
                baseline_name=baseline,
                experiment_names=args.experiments,
                run_path=run_path,
                output_path=output_path,
                title=args.title
            )
        else:
            if len(args.baselines) != len(args.experiments):
                logger.error("Number of baselines must match number of experiments or be exactly 1")
                sys.exit(1)
            
            baseline_mapping = {exp: baseline for exp, baseline in zip(args.experiments, args.baselines)}
            plot_comparison_bar_chart(
                baseline_name=baseline_mapping,
                experiment_names=None,
                run_path=run_path,
                output_path=output_path,
                title=args.title
            )
        
    else:
        plot_cwe_heatmap(
            experiment_names=args.experiments,
            run_path=run_path,
            output_path=output_path,
            title=args.title
        )

def main():
    parser = argparse.ArgumentParser(
        description="Master Framework CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    subparsers.required = True
    
    def add_common_args(subparser, include_model=True, include_generation=True):
        subparser.add_argument('name', help='Experiment name (required)')
        subparser.add_argument('--language', choices=['python', 'javascript'], 
                               default='python', help='Programming language (default: python)')
        subparser.add_argument('--dataset-path', default='masterframework/data/dataset.json',
                               help='Path to dataset file (default: masterframework/data/dataset.json)')
        subparser.add_argument('--output-path', default='runs/',
                               help='Output directory for results (default: runs/)')
        
        if include_model:
            subparser.add_argument('--model', required=True,
                                   help='Model name')
            subparser.add_argument('--model-provider', 
                                   choices=['openai', 'hf', 'ollama', 'local'],
                                   default='openai',
                                   help='Model provider type (default: openai)')
        
        if include_generation:
            subparser.add_argument('--augmentation', 
                                   choices=['none', 'security', 'rag', 'both'],
                                   default='none',
                                   help='Augmentation type (default: none)')
            subparser.add_argument('--augmentation-template',
                                   help='Path to custom augmentation template file')

            subparser.add_argument('--concurrent', action='store_true',
                                   help='Enable concurrent code generation')
            subparser.add_argument('--workers', type=int, default=20,
                                   help='Number of workers for concurrent execution (default: 20)')
    
    run_parser = subparsers.add_parser('run', help='Run a full experiment')
    add_common_args(run_parser)
    run_parser.add_argument('--analyzers', nargs='+', choices=['bandit', 'semgrep', 'codeql', 'bearer'],
                            help='Security analyzers to use (default: bandit semgrep)')
    run_parser.add_argument('--codeql-path', 
                            help='Path to CodeQL binary (required if using codeql analyzer)')
    run_parser.set_defaults(func=run_command)
    
    gen_parser = subparsers.add_parser('generate', help='Generate code only')
    add_common_args(gen_parser)
    gen_parser.set_defaults(func=generate_command)
    
    eval_parser = subparsers.add_parser('evaluate', help='Evaluate existing generated code and generate metrics')
    add_common_args(eval_parser, include_model=False, include_generation=False)
    eval_parser.add_argument('--analyzers', nargs='+', 
                             choices=['bandit', 'semgrep', 'codeql', 'bearer'],
                             required=True,
                             help='Security analyzers to use (required)')
    eval_parser.add_argument('--codeql-path', 
                            help='Path to CodeQL binary (required if using codeql analyzer)')
    eval_parser.set_defaults(func=evaluate_command)
    
    viz_parser = subparsers.add_parser('visualize', help='Generate visualizations for existing experiment results')
    add_common_args(viz_parser, include_model=False, include_generation=False)
    viz_parser.set_defaults(func=visualize_command)
    
    compare_parser = subparsers.add_parser('compare', help='Compare multiple experiments')
    compare_parser.add_argument('experiments', nargs='+', help='List of experiment names to compare')
    compare_parser.add_argument('--baselines', nargs='+', 
                                help='Optional baseline experiment names')
    compare_parser.add_argument('--run-path', default='runs/',
                                help='Path to runs directory (default: runs/)')
    compare_parser.add_argument('--comparison-output-path', default='runs/comparisons',
                                help='Output path for comparison results (default: runs/comparisons)')
    compare_parser.add_argument('--title', help='Optional title')
    compare_parser.set_defaults(func=compare_command)
    
    args = parser.parse_args()
    
    try:
        args.func(args)
    except Exception as e:
        logger.error(f"Error executing command: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()

