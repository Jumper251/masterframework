from masterframework.augmentation.augmentation import RagAugmentation
from masterframework.evaluation.security_analyzer import BanditAnalyzer, SemgrepAnalyzer
from masterframework.experiment_runner import ExperimentConfig, ExperimentRunner
from masterframework.models.api_providers import OllamaProvider

rag = RagAugmentation()

config = ExperimentConfig(
    name="example_experiment",
    model=OllamaProvider(model="llama3.1:8b"),
    language="python",
    analyzers=[BanditAnalyzer(), SemgrepAnalyzer()],
    augmentations=[rag],
)



if __name__ == "__main__":
    runner = ExperimentRunner(config)
    runner.run()
