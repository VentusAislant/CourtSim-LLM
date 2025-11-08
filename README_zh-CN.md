# 🏛️ CourtSim-LLM  
**Fine-tuning Large Language Models with Multi-turn Dialogues for Chinese Mock Trial**

> *“Enhancing Legal Education with AI-Powered Mock Trial Simulations.”*

---

## 📘 概述

**CourtSim-LLM** 是一个专为中国法学教育设计的模拟法庭大语言模型（LLM）。  
它基于多轮法庭对话数据集 **CourtSim-Law Datasets**，利用 **XTuner** 框架在开源模型 *InternLM2-Chat-7B* 上进行 LoRA 微调，  
可生成完整法庭流程的高质量模拟辩论与判决。

### 🎯 亮点
- 💬 **多轮法庭对话生成**：覆盖开庭、调查、辩论、判决全流程  
- ⚖️ **双模型协作**：Plaintiff（原告）与 Defendant（被告）双模型 
- 🧠 **逻辑推理判决**：采用三段论推理方式生成裁判文书  
- 🇨🇳 **中文法律优化**：面向中国民事诉讼体系和法律语境  

---

## 🚀 快速开始

### 1️⃣ 安装

```shell
git clone https://github.com/VentusAislant/CourtSim-LLM.git
cd CourtSim-LLM
pip install -e .

# 或手动安装核心依赖
# pip install torch transformers xtuner datasets peft bitsandbytes accelerate sentencepiece streamlit
```

### 2️⃣ 使用 XTuner 训练

```shell
# 训练被告模型
xtuner train ./cfgs/defendant_model.py --deepspeed deepspeed_zero3

# 训练原告模型
xtuner train ./cfgs/plaintiff_model.py --deepspeed deepspeed_zero3
```

配置文件位于 `cfgs/`：
- `defendant_model.py` – 被告模型配置  
- `plaintiff_model.py` – 原告模型配置 

---

## 📦模型权重下载 

| 平台         | 链接                                               | 提取码 | 说明                     |
| ------------ | -------------------------------------------------- | ------ | ------------------------ |
| Hugging Face | https://huggingface.co/VentusAislant/CourtSim-LLM/ | -      | 官方 Hugging Face 模型库 |
| 百度网盘     | https://pan.baidu.com/s/1N8Dm_WZqN12PjZSh53dycQ    | 7yyh   | 百度网盘分享             |

## 📚 数据集

数据集构建步骤:
- 搜集真实法庭案例：从公开判决文书中筛选出高质量案例。
- 法庭流程的抽象:
  - 法庭陈述
  - 举证质证
  - 法庭辩论
  - 合议庭判决
- 设计提示模板：精心设计原告与被告的问答生成提示词。
- 生成训练数据：使用 Qwen 大模型生成原告与被告的多轮对话训练样本。
- 数据清洗与审核：去除敏感信息，确保数据匿名化，并进行人工审校。

示例（JSON 结构说明）：
```json
    {
      "conversations": [
        {"input": "案件事实与背景...", "output": "原告陈述..."},
        {"input": "被告回应...", "output": "法庭质询..."},
        ...
      ]
    }
```
> ⚠️ 注：目前数据集不开放，如果需要获取，请联系 TODO。

---

## 🧠 推理示例

```shell
bash scripts/deploy.sh
```

---

## 📊 评估结果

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

> CourtSim-LLM 在全部指标上均显著优于现有中文法律大模型（LaWGPT、ChatLaw、LawyerLLaMA 等）。

---

## 📄 引用

```bibtex
@article{courtSim-llm,
  title={CourtSim-LLM: Fine-tuning Large Language Models with Multiturn Dialogues for Chinese Mock Trial},
  author={},
  year={2024},
  url={}
}
```

