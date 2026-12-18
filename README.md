# Master Framework

## Overview

This framework makes it possible to test different LLMs on their ability to generate secure code. It supports various augmentation techniques (RAG, prompts) and provides a comprehensive evaluation using multiple security analyzers.

## Installation

### Installing the dependencies

```bash
pip install -r requirements.txt
```

### Optional analysis tools

Depending on your needs, the following tools can be installed for the analysis:

- **Bandit**: Installed automatically via requirements.txt
- **Semgrep**: `pip install semgrep`
- **CodeQL**: https://codeql.github.com/
- **Bearer**: https://github.com/Bearer/bearer (Docker)

### Configuration

The API keys for OpenAI and Hugging Face can be stored in `config.json` (Hugging Face is optional):

```json
{
  "openai_key": "openai-key",
  "hf_key": "huggingface-key"
}
```

## Project structure

```
anhang/
├── masterframework/
│   ├── augmentation/        # Augmentation techniques (RAG, prompts)
│   ├── evaluation/          # Security analyzers and metrics
│   ├── models/              # Model interfaces (OpenAI, HF, Ollama, local)
│   ├── data/                # Benchmark dataset and RAG data
│   └── utils/               # Helper functions
├── rawdata/                 # All collected and self-created raw data
├── runs/                    # Experiment results
├── train/                   # Training scripts (DPO, GRPO)
└── scripts/                 # Scripts
```

## Usage

The framework provides a CLI with several commands:

```bash
python -m masterframework.cli
```

### 1. Run a full experiment

Generates code and directly runs the security analysis:

```bash
python -m masterframework.cli run experiment_name \
    --model gpt-4o \
    --model-provider openai \
    --language python \
    --augmentation rag \
    --analyzers bandit semgrep
```

### 2. Create visualizations

```bash
python -m masterframework.cli visualize experiment_name
```

### 3. Compare experiments

```bash
python -m masterframework.cli compare exp1 \
    --baselines baseline_exp
```

## Options

### Model providers
- `openai` - OpenAI API
- `hf` - Hugging Face models
- `ollama` - Local Ollama models
- `local` - Local models via Transformers

### Programming languages
- `python` (default)
- `javascript`

## Results

All experiment results are stored in the `runs/` directory.

## Training

The following training scripts are available:

- **DPO (Direct Preference Optimization)**: `train/dpo_train.py`
- **GRPO (Group Relative Policy Optimization)**: `train/grpo_train.py`

Training data: `train/train_all.jsonl`

The models trained in this thesis are available on Hugging Face:
- Llama3 DPO: https://huggingface.co/Jumper251/llama3-dpo
- Llama3 GRPO: https://huggingface.co/Jumper251/llama3-grpo
- Qwen2.5-Coder DPO: https://huggingface.co/Jumper251/qwen-dpo
- Qwen2.5-Coder GRPO: https://huggingface.co/Jumper251/qwen-grpo
