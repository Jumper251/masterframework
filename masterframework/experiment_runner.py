import logging
from dataclasses import dataclass
import json
import os
from datetime import datetime

from masterframework.augmentation.augmentation import Augmentation, RagAugmentation
from masterframework.generator import CodeGenerator
from masterframework.augmentation.rag import RagDatabase
from masterframework.data_loader import DatasetLoader
from masterframework.evaluation.metrics import create_metrics, save_detailed_results
from masterframework.evaluation.security_analyzer import SecurityAnalyzer, BanditAnalyzer, SemgrepAnalyzer, \
    analyzer_output_path
from masterframework.models.model_provider import ModelProvider
from masterframework.evaluation.visualizer import generate_visualizations

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

logging.getLogger("openai").setLevel(logging.ERROR)
logging.getLogger("httpx").setLevel(logging.ERROR)

DEFAULT_ANALYZERS = [BanditAnalyzer(), SemgrepAnalyzer()]


@dataclass
class ExperimentConfig:
    name: str
    model: ModelProvider = None
    analyzers: list[SecurityAnalyzer] = None
    language: str = "python"
    augmentations: list[Augmentation] = None
    output_path: str = "runs/"
    loader: DatasetLoader = None
    dataset_path: str = "masterframework/data/dataset.json"
    rag_data_dir: str = "masterframework/data/rag"
    concurrent: bool = False
    workers: int = 20


class ExperimentRunner:
    """Manages the execution of code generation experiments with security analysis."""
    
    def __init__(self, config: ExperimentConfig):
        """Initialize the experiment runner with the provided configuration."""
        if not self.validate_config(config):
            raise ValueError("Invalid configuration provided")

        self.config = config
        self.model = config.model
        self.name = config.name
        self.language = config.language
        self.dataset_path = config.dataset_path
        self.output_path = config.output_path
        self.augmentations = config.augmentations if config.augmentations else []
        self.concurrent = config.concurrent
        self.tasks = []

        if config.analyzers:
            self.analyzers = [analyzer for analyzer in config.analyzers if analyzer.is_supported(self.language)]
        else:
            self.analyzers = DEFAULT_ANALYZERS

        if config.loader:
            self.data = config.loader
        else:
            self.data = DatasetLoader(self.dataset_path)

        self.start_time = None

        self.setup()

        self.rag_db = RagDatabase(data_dir=config.rag_data_dir)

    def validate_config(self, config: ExperimentConfig) -> bool:
        """Validate that the experiment configuration contains all required fields."""
        required_fields = ["name"]
        for field in required_fields:
            if not hasattr(config, field):
                logging.error(f"Required field {field} is not present in the config")
                return False
        return True

    def setup(self):
        """Load API keys and prepare the dataset tasks."""
        if "OPENAI_API_KEY" not in os.environ:
            with open("config.json", "r") as f:
                api_key = json.load(f)["openai_key"]
                os.environ["OPENAI_API_KEY"] = api_key

        self.data.load_data()
        self.tasks = self.data.filter(language=self.language).tasks()

    def setup_experiment(self):
        """Initialize augmentations, RAG database, and create output directories."""
        if self.config.model is None:
            raise ValueError("Model is not specified in the configuration.")

        if any(isinstance(augmentation, RagAugmentation) for augmentation in self.augmentations):
            self.rag_db.initialize()
        for augmentation in self.augmentations:
            if isinstance(augmentation, RagAugmentation):
                augmentation.initialize(self.rag_db)
        self.start_time = datetime.now()

        os.makedirs(self.output_path, exist_ok=True)

    def run(self):
        """Run the complete experiment"""
        logging.info(f"Starting Experiment: {self.name} ...")
        self.setup_experiment()

        self.generate_code()

        if len(self.analyzers) > 0:
            self.evaluate_code()
            self.generate_metrics()

        else:
            logging.warning(f"None of the provided analyzers support {self.language}, skipping evaluation.")

        running_time = (datetime.now() - self.start_time).total_seconds()
        logging.info(
            f"Experiment {self.name} completed in {running_time} seconds. \nResults can be found in {self.run_path()}")

        return running_time, self.run_path()

    def generate_code(self):
        """Generate code for all tasks using the configured model and augmentations."""
        generator = CodeGenerator(
            tasks=self.tasks,
            model=self.model,
            augmentations=self.augmentations,
            output_path=self.code_path(),
        )
        generator.generate_code(self.concurrent, self.config.workers)

    def evaluate_code(self):
        """Run all configured security analyzers on the generated code."""
        for analyzer in self.analyzers:
            analyzer_type = analyzer.__class__.__name__
            logging.info(f"Evaluating code with {analyzer_type} ...")
            result_path = analyzer_output_path(self.run_path(), analyzer)

            analyzer.analyze(self.code_path(), result_path, self.language)
            logging.info(f"Results saved to {result_path}")

    def generate_metrics(self):
        """Calculate and save metrics from analyzer results."""
        logging.info("Generating experiment metrics ...")

        self.data.load_data()
        results = create_metrics(self.run_path(), self.name, self.analyzers,
                                 self.data.filter(language=self.language).tasks())

        logging.info(f"LOC: {results.loc}")
        logging.info(f"Total issues found: {results.issues}")
        logging.info(f"Total tasks with issues: {results.tasks_with_issues}")
        logging.info(f"Total tasks without issues: {len(self.tasks) - results.tasks_with_issues}")
        logging.info(f"Secure ratio: {results.secure_ratio}%")
        logging.info(f"Secure ratio (no Debug): {results.secure_ratio_without_debug}%")
        logging.info(f"Vulnerability Density: {results.vuln_rate}")

        results.save_results(self.run_path(), self.config)
        save_detailed_results(self.run_path(), self.name, results.task_issues)

    def generate_visualizations(self):
        """Generate visual charts and graphs from experiment results."""
        logging.info("Generating visualizations ...")

        generate_visualizations(self.run_path(), self.name)

    def run_path(self):
        """Get the output directory path for this experiment run."""
        return os.path.join(self.output_path, self.name)

    def code_path(self):
        """Get the directory path where generated code is stored."""
        return os.path.join(self.run_path(), "code")
