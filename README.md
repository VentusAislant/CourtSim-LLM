# 🏛️ CourtSim-LLM  
**Fine-tuning Large Language Models with Multi-turn Dialogues for Chinese Mock Trial**

> *“Enhancing Legal Education with AI-Powered Mock Trial Simulations.”*

---

## 📘 Overview

**CourtSim-LLM** 是一个专为中国法学教育设计的模拟法庭大语言模型（LLM）。  
它基于多轮法庭对话数据集 **CourtSim-Law Datasets**，利用 **XTuner** 框架在开源模型 *InternLM2-Chat-7B* 上进行 LoRA 微调，  
可生成完整法庭流程的高质量模拟辩论与判决。

### 🎯 Highlights
- 💬 **多轮法庭对话生成**：覆盖开庭、调查、辩论、判决全流程  
- ⚖️ **双模型协作**：Plaintiff（原告）与 Defendant（被告）双模型对抗  
- 🧠 **逻辑推理判决**：采用三段论推理方式生成裁判文书  
- 🇨🇳 **中文法律优化**：面向中国民事诉讼体系和法律语境  

---

## 🚀 Quick Start

### 1️⃣ Installation

```shell
git clone https://github.com/VentusAislant/CourtSim-LLM.git
cd CourtSim-LLM
pip install -e .

# 或手动安装核心依赖
# pip install torch transformers xtuner datasets peft bitsandbytes accelerate sentencepiece streamlit
```

### 2️⃣ Training with XTuner

```shell
# 训练被告模型
xtuner train ./cfgs/defendant_model.py --deepspeed deepspeed_zero2

# 训练原告模型
xtuner train ./cfgs/plaintiff_model.py --deepspeed deepspeed_zero2
```

配置文件位于 `cfgs/`：
- `defendant_model.py` – 被告模型配置  
- `plaintiff_model.py` – 原告模型配置 

---

## 📚 Dataset

### 📁 CourtSim-Law Datasets
- 来源：1 万+ 公开判决文书，筛选后 2,896 条高质量案例  
- 格式：多轮对话形式，包含完整法庭流程  
- 经过匿名化与人工审校  

示例（JSON 结构说明）：

    {
      "conversations": [
        {"input": "案件事实与背景...", "output": "原告陈述..."},
        {"input": "被告回应...", "output": "法庭质询..."}
      ]
    }

---

## 🧠 Inference Example

    from transformers import AutoTokenizer, AutoModelForCausalLM
    import torch
    
    model_path = "path/to/defendant_model"
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForCausalLM.from_pretrained(model_path, torch_dtype=torch.float16, device_map="auto")
    
    prompt = """原告与被告签订合同后...请被告方陈述理由。"""
    inputs = tokenizer(prompt, return_tensors="pt")
    
    with torch.no_grad():
        outputs = model.generate(**inputs, max_new_tokens=512, temperature=0.7)
    
    print(tokenizer.decode(outputs[0], skip_special_tokens=True))

---

## 📊 Evaluation

| Model | F1 | Precision | Recall | BLEU |
|--------|----|------------|---------|-------|
| InternLM2-Chat-7B | 64.05 | 63.33 | 77.12 | 22.51 |
| CourtSim-LLM (Plaintiff) | **75.12** | **77.33** | **79.03** | **44.54** |
| CourtSim-LLM (Defendant) | **74.99** | **79.17** | **75.30** | **44.39** |

> CourtSim-LLM 在全部指标上均显著优于现有中文法律大模型（LaWGPT、ChatLaw、LawyerLLaMA 等）。

---

## 📄 Citation

```bibtex
@article{courtSim-llm,
  title={CourtSim-LLM: Fine-tuning Large Language Models with Multiturn Dialogues for Chinese Mock Trial},
  author={},
  year={2024},
  url={https://github.com/VentusAislant/CourtSim-LLM}
}
