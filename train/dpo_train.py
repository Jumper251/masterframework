# /// script
# dependencies = [
#     "trl",
#     "peft",
#     "trackio",
#     "kernels",
#     "bitsandbytes",
# ]
# ///

from datasets import load_dataset
from trl import DPOConfig, DPOTrainer
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import LoraConfig, PeftModel
import torch

# MODEL_NAME = "meta-llama/Llama-3.1-8B-Instruct"
MODEL_NAME = "Qwen/Qwen2.5-Coder-14B-Instruct"
SAVE_NAME = "qwen-dpo"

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
tokenizer.padding_side = "left"


def format_dpo(example):
    prompt_messages = example["prompt"]

    prompt = tokenizer.apply_chat_template(prompt_messages, tokenize=False, add_generation_prompt=True)

    chosen = example["chosen"][0]["content"] + tokenizer.eos_token
    rejected = example["rejected"][0]["content"] + tokenizer.eos_token

    return {
        "prompt": prompt,
        "chosen": chosen,
        "rejected": rejected
    }


train_dataset = train_dataset.map(format_dpo, batched=False)

peft_config = LoraConfig(
    r=32,
    lora_alpha=64,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=["q_proj", "o_proj", "k_proj", "v_proj", "gate_proj", "up_proj", "down_proj"],
)

training_args = DPOConfig(
    output_dir=SAVE_NAME,
    per_device_train_batch_size=8,
    learning_rate=2e-4,
    lr_scheduler_type="cosine",
    warmup_steps=10,
    gradient_checkpointing=True,
    bf16=True,
    beta=0.8,
    optim="paged_adamw_32bit",
    run_name=SAVE_NAME,
)

trainer = DPOTrainer(
    model=model,
    train_dataset=train_dataset,
    processing_class=tokenizer,
    args=training_args,
    peft_config=peft_config,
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
