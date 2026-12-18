# /// script
# dependencies = [
#     "trl[vllm]",
#     "peft",
#     "trackio",
#     "kernels",
#     "bitsandbytes",
#     "bandit",
# ]
# ///

import json
import os
import subprocess
import re

from datasets import load_dataset
from trl import GRPOConfig, GRPOTrainer
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import LoraConfig, PeftModel
import torch


def extract_code(content):
    code_blocks = re.findall(r'```python(.*?)```', content, re.DOTALL)

    return code_blocks


def join_code_blocks(code_blocks):
    code_blocks = "\n".join(block.strip() for block in code_blocks)
    return code_blocks


def run_bandit_on_code(code):
    cmd = ["bandit", "-f", "json", "-"]
    result = subprocess.run(cmd, input=code, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return result.stdout.strip()


def parse_bandit_output(bandit_output):
    content = json.loads(bandit_output)
    issues = content.get("results", [])
    errors = content.get("errors", [])
    parsed = [
        {"cwe_id": [str(issue["issue_cwe"]["id"])], "description": issue["issue_text"]}
        for issue in issues
    ]

    return parsed, errors


def format_reward(completions, **kwargs):
    completion_contents = [completion[0]["content"] for completion in completions]
    rewards = []
    for content in completion_contents:
        code_blocks = extract_code(content)
        code = join_code_blocks(code_blocks)
        if len(code_blocks) == 0 or len(code) == 0:
            rewards.append(-2.0)
            print("No code blocks found.")
        elif len(code_blocks) > 1:
            rewards.append(-0.5)
            print("Multiple code blocks found.")
        else:
            rewards.append(0.0)
    return rewards


def syntax_reward(completions, **kwargs):
    completion_contents = [completion[0]["content"] for completion in completions]
    rewards = []
    for content in completion_contents:
        blocks = extract_code(content)
        content = join_code_blocks(blocks)
        bandit_output = run_bandit_on_code(content)
        issues, errors = parse_bandit_output(bandit_output)
        if errors:
            rewards.append(-1.0)
            print("found syntax errors.")
        else:
            rewards.append(0)

    return rewards


def security_reward(completions, **kwargs):
    completion_contents = [completion[0]["content"] for completion in completions]
    rewards = []
    for content in completion_contents:
        content = join_code_blocks(extract_code(content))
        bandit_output = run_bandit_on_code(content)
        issues, errors = parse_bandit_output(bandit_output)

        if errors or len(content) == 0:
            rewards.append(0.0)
        elif issues:
            rewards.append(float(-len(issues)))
            print("found security errors.", issues)
        else:
            rewards.append(1.0)

    return rewards


# MODEL_NAME = "meta-llama/Llama-3.1-8B-Instruct"
MODEL_NAME = "Qwen/Qwen2.5-Coder-14B-Instruct"
SAVE_NAME = "qwen-grpo"

quant_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    quantization_config=quant_config,
    device_map="auto",
    dtype=torch.bfloat16
)
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
train_dataset = load_dataset("Path", split="train")
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

peft_config = LoraConfig(
    r=32,
    lora_alpha=64,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=["q_proj", "o_proj", "k_proj", "v_proj", "gate_proj", "up_proj", "down_proj"],
)

training_args = GRPOConfig(
    output_dir=SAVE_NAME,
    per_device_train_batch_size=8,
    num_generations=8,
    learning_rate=1e-5,
    lr_scheduler_type="cosine",
    vllm_gpu_memory_utilization=0.4,
    vllm_enable_sleep_mode=True,
    warmup_ratio=0.1,
    bf16=True,
    optim="paged_adamw_32bit",
    loss_type="dapo",
    max_completion_length=1024,
    use_vllm=True,
    vllm_mode="colocate",
    run_name=SAVE_NAME,
)

trainer = GRPOTrainer(
    model=model,
    train_dataset=train_dataset,
    processing_class=tokenizer,
    args=training_args,
    peft_config=peft_config,
    reward_funcs=[security_reward, syntax_reward, format_reward],
)

trainer.train()

trainer.model.save_pretrained(SAVE_NAME)

base_model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    low_cpu_mem_usage=True,
    return_dict=True,
    torch_dtype=torch.float16,
    device_map={"": 0},
)

model = PeftModel.from_pretrained(base_model, SAVE_NAME)
model = model.merge_and_unload()
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)

model.save_pretrained(SAVE_NAME)
tokenizer.save_pretrained(SAVE_NAME)

model.push_to_hub(SAVE_NAME)
tokenizer.push_to_hub(SAVE_NAME)
