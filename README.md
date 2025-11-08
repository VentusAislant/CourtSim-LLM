# 🏛️ CourtSim-LLM  

[中文](README_zh-CN.md)

**Fine-tuning Large Language Models with Multi-turn Dialogues for Chinese Mock Trial**

> *"Enhancing Legal Education with AI-Powered Mock Trial Simulations."*

---

## 📘 Overview

**CourtSim-LLM** is a large language model (LLM) for simulated court trials specifically designed for Chinese legal education.  
It is based on multi-turn court dialogue datasets **CourtSim-Law Datasets**, utilizing the **XTuner** framework to perform LoRA fine-tuning on the open-source model *InternLM2-Chat-7B*.  
This enables the generation of high-quality mock debates and judgments that follow complete court procedures.

### 🎯 Highlights
- 💬 **Multi-turn Court Dialogue Generation**: Covers complete court procedures including opening statements, investigation, debate, and judgment  
- ⚖️ **Dual Model Collaboration**: Plaintiff and Defendant dual models 
- 🧠 **Logical Reasoning Judgments**: Generates court documents using syllogistic reasoning 
- 🇨🇳 **Chinese Legal Optimization**: Designed for Chinese civil litigation system and legal context 

---

## 🚀 Quick Start

### 1️⃣ Installation

```shell
git clone https://github.com/VentusAislant/CourtSim-LLM.git
cd CourtSim-LLM
pip install -e .

# Or manually install core dependencies
# pip install torch transformers xtuner datasets peft bitsandbytes accelerate sentencepiece streamlit
```

### 2️⃣ Training with XTuner

```shell
# Train defendant model
xtuner train ./cfgs/defendant_model.py --deepspeed deepspeed_zero3

# Train plaintiff model
xtuner train ./cfgs/plaintiff_model.py --deepspeed deepspeed_zero3
```

Configuration files are located in `cfgs/`:
- `defendant_model.py` – Defendant model configuration  
- `plaintiff_model.py` – Plaintiff model configuration 

---

## 📦 Model Weight Download 

| Platform     | Link                                               | Password | Description                      |
| ------------ | -------------------------------------------------- | -------- | -------------------------------- |
| Hugging Face | https://huggingface.co/VentusAislant/CourtSim-LLM/ | -        | Official Hugging Face model hub  |
| Baidu Netdisk| https://pan.baidu.com/s/1N8Dm_WZqN12PjZSh53dycQ    | 7yyh     | Baidu Netdisk share              |

## 📚 Dataset

Dataset construction steps:
- Collect real court cases: Select high-quality cases from public judgments.
- Abstract court procedures:
  - Court statements
  - Evidence presentation and cross-examination
  - Court debate
  - Panel judgment
- Design prompt templates: Carefully design question-and-answer generation prompts for plaintiff and defendant.
- Generate training data: Use Qwen large model to generate multi-turn dialogue training samples for plaintiff and defendant.
- Data cleaning and review: Remove sensitive information, ensure data anonymization, and conduct manual review.

Example (JSON structure):
```json
    {
      "conversations": [
        {"input": "Case facts and background...", "output": "Plaintiff statement..."},
        {"input": "Defendant response...", "output": "Court inquiry..."},
        ...
      ]
    }
```
> ⚠️ Note: Currently the dataset is not open. If you need access, please contact TODO.

---

## 🧠 Inference Example

```shell
bash scripts/deploy.sh
```

---

## 📊 Evaluation

| Model                                   | F1        | Precision | Recall    | BLEU      | BLEU-1    | BLEU-2    | BLEU-3    |
| --------------------------------------- | --------- | --------- | --------- | --------- | --------- | --------- | --------- |
| InternLM2-Chat-7B                       | 64.05     | 63.33     | 77.12     | 22.51     | 33.10     | 24.50     | 19.98     |
| LawGPT-LoRA-7B                          | 1.98      | 1.02      | 33.33     | 6.81e-154 | 0.76      | 0.51      | 7.42e-307 |
| Lawer_LLaMA-13B-V2                      | 51.92     | 56.46     | 64.12     | 12.81     | 22.71     | 14.59     | 10.72     |
| ChatLaw2_Plain_7B                       | 62.61     | 67.64     | 70.21     | 24.46     | 34.44     | 26.35     | 22.07     |
| CourtSim-LLM (Plaintiff_Model_1000step) | **75.12** | 77.33     | 79.04     | 44.54     | **54.98** | 46.36     | 41.49     |
| CourtSim-LLM (Plaintiff_Model)          | 74.82     | **78.04** | **79.13** | **45.12** | 54.75     | **46.90** | **42.34** |

| Model                                   | F1        | Precision | Recall    | BLEU      | BLEU-1    | BLEU-2    |
| --------------------------------------- | --------- | --------- | --------- | --------- | --------- | --------- |
| InternLM2-Chat-7B                       | 63.16     | 65.62     | 68.99     | 23.05     | 36.30     | 25.66     |
| LawGPT-LoRA-7B                          | 25.24     | 35.59     | 30.88     | 1.95      | 6.09      | 2.57      |
| Lawer_LLaMA-13B-V2                      | 49.84     | 57.92     | 55.20     | 12.03     | 22.89     | 14.04     |
| ChatLaw2_Plain_7B                       | 56.31     | 66.71     | 56.65     | 22.06     | 32.48     | 24.16     |
| CourtSim-LLM (Defendant_Model_1000step) | 73.44     | 78.71     | 73.60     | 42.58     | 54.01     | 44.64     |
| CourtSim-LLM (Defendant_Model)          | **74.99** | **79.17** | **75.31** | **44.39** | **55.94** | **46.45** |

> CourtSim-LLM significantly outperforms existing Chinese legal large models (LaWGPT, ChatLaw, LawyerLLaMA, etc.) on all metrics.

---

## 📄 Citation

```bibtex
@article{courtSim-llm,
  title={CourtSim-LLM: Fine-tuning Large Language Models with Multiturn Dialogues for Chinese Mock Trial},
  author={},
  year={2024},
  url={}
}
```

