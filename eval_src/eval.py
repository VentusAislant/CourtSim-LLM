import argparse
import collections
import json
import os.path

from eval import calculate_f1score, normalize_word
from llmtuner import ChatModel
from torch.utils.data import Dataset, DataLoader
from nltk.translate.bleu_score import sentence_bleu
from tabulate import tabulate
from tqdm import tqdm
class EvalDataset(Dataset):
    def __init__(self, test_data_file_path):
        with open(test_data_file_path, 'r') as f:
            self.data = json.load(f)

    def __getitem__(self, item):
        return self.data[item]

    def __len__(self):
        return len(self.data)

def main():
    chat_model = ChatModel()
    dataset = EvalDataset(chat_model.data_args.test_file_path)
    
    dataset = dataset[:1000]

    scores = collections.defaultdict(list)

    for sample in tqdm(dataset):
        try:
            query = sample["instruction"]
            history = sample["history"]
            expected_output = sample["output"]
        except Exception as e:
            print(sample)

        predicted_output = ""
        for new_text in chat_model.stream_chat(query, history):
            predicted_output += new_text

        gt_value = str(expected_output).lower()
        pred_value = str(predicted_output).lower()

        gt_value = normalize_word(gt_value)
        pred_value = normalize_word(pred_value).replace('assistant:', '').strip()
        print("GT: " + gt_value, "\nPred: " + pred_value)

        f1_score, precision, recall = calculate_f1score(pred_value, gt_value, isChinese=True)

        scores['f1'].append(f1_score)
        scores['precision'].append(precision)
        scores['recall'].append(recall)

        b_score = sentence_bleu(references=[str(gt_value).lower().strip()],
                                hypothesis=str(pred_value).lower().strip())
        b_score_1 = sentence_bleu(references=[str(gt_value).lower().strip()],
                                  hypothesis=str(pred_value).lower().strip(), weights=(1, 0, 0, 0))
        b_score_2 = sentence_bleu(references=[str(gt_value).lower().strip()],
                                  hypothesis=str(pred_value).lower().strip(), weights=(0, 1, 0, 0))
        b_score_3 = sentence_bleu(references=[str(gt_value).lower().strip()],
                                  hypothesis=str(pred_value).lower().strip(), weights=(0, 0, 1, 0))

        scores['bleu_score'].append(b_score)
        scores['bleu_score_1'].append(b_score_1)
        scores['bleu_score_2'].append(b_score_2)
        scores['bleu_score_3'].append(b_score_3)

    f1_score = sum(scores['f1']) / len(scores['f1'])
    precision = sum(scores['precision']) / len(scores['precision'])
    recall = sum(scores['recall']) / len(scores['recall'])

    bleu_score = sum(scores['bleu_score']) / len(scores['bleu_score'])
    bleu_score_1 = sum(scores['bleu_score_1']) / len(scores['bleu_score_1'])
    bleu_score_2 = sum(scores['bleu_score_2']) / len(scores['bleu_score_2'])
    bleu_score_3 = sum(scores['bleu_score_3']) / len(scores['bleu_score_3'])

    table_list = [
        ['f1 score', f1_score * 100],
        ['precision', precision * 100],
        ['recall', recall * 100],
        ['bleu_score', bleu_score * 100],
        ['bleu_score_1', bleu_score_1 * 100],
        ['bleu_score_2', bleu_score_2 * 100],
        ['bleu_score_3', bleu_score_3 * 100],
    ]
    return tabulate(table_list, headers=['Metric', 'Performance'])


if __name__ == "__main__":
    # results = main()
    # print(results)
    # with open("results.txt", 'w', encoding='utf-8') as f:
    #     f.write(results)
    # print(f'Save results to results.txt')
    #
    parser = argparse.ArgumentParser(description="Process some results and save them to a file.")
    parser.add_argument('--result_save_path', type=str, default='results.txt', help='Path to save the results')

    args, unknown_args = parser.parse_known_args()
    # args = parser.parse_args()
    results = main()
    print(results)

    result_save_dir = os.path.dirname(args.result_save_path)
    os.makedirs(result_save_dir, exist_ok=True)

    # 将结果保存到指定的文件中
    with open(args.result_save_path, 'w', encoding='utf-8') as f:
        f.write(results)
    print(f'Saved results to {args.result_save_path}')