# ConSatQA 多约束事实问答评测基准

[English](README.md) · [数据下载](downloads.md) · [字段说明](docs/schema.md) · [完整实验表](results/README.md) · [构建与提示词](docs/construction.md)

ConSatQA 评估检索增强生成系统能否找到一个同时满足全部显式约束的答案，并在解释中逐项说明证据。论文报告了 283,289 道中英文问题，覆盖 20 个领域、6 种图结构，每题包含 2–6 项显式语义约束。数据集用于评测，没有官方训练集或开发集划分。

## 数据下载

| 子集 | 知识来源 | 语言 | 问题数 |
|---|---|---|---:|
| [ConSatQA-FB](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-FB.zip) | FB15K-237 | 英语 | 176,972 |
| [ConSatQA-CM](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-CM.zip) | CPubMed-KG | 中文 | 93,871 |
| [ConSatQA-UD](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-UD.zip) | 从 UltraDomain 构建的 UD-KG | 英语 | 12,446 |

各 ZIP 已包含 `ConSatQA-Dataset/` 顶层目录。解压至仓库的上一级后，从 `data/ConSatQA-*/*/queries/queries.csv` 读取正式记录。`queries/parts/` 保留了来源记录，请避免重复计数。证据和来源路径均相对于图结构目录。每个子集、每种结构都提供了 [20 条样例](samples)，可直接运行[完整示例](README.md#try-a-question)。

把下载的 ZIP 放在仓库根目录后，可用以下命令核验数据包并复算论文表格中的汇总指标。两个脚本都无需调用模型。

```sh
python scripts/verify_release.py ConSatQA-FB.zip ConSatQA-CM.zip ConSatQA-UD.zip
python scripts/analyze_results.py
```

**数据覆盖情况。** 所有问题均可定位到 GraphML 文件。279,418 条记录有配套的 TXT 段落，ConSatQA-CM 中另有 3,871 条记录仅提供图证据。两条 Bridge-Star 记录的原始答案为空。请参考[数据卡](dataset_card.md#coverage-and-limitations)说明评测时采用的样本范围和分母。医学子集不可用于临床决策。

## 评测与分析

同一子集内，各 RAG 系统使用相同的问题和共享的支持段落语料库。推理阶段不提供金标准答案、参考子图、结构标签和问题到段落的映射。五种常规 RAG 方法取各自检索结果的前五项。MC-RAG 从共享语料构图并检索匹配子图。另设无检索的 GPT 5.6-sol 基线。

答案层面报告 Hit@1、Precision、Recall 和 F1。解释层面使用赋能分数 Emp.S，将逻辑连贯性得分（0–2）与正确覆盖的显式约束比例（0–1）相加。

- [全量评测](results/table3_main.csv)中，RAPTOR 和 KAG 在 ConSatQA-FB 上的 Hit@1 分别为 41.1% 和 40.8%，F1 均为 0.41，Emp.S 分别为 0.13 和 1.13。
- [结构均衡评测](results/table4_structure.csv)每种结构取 1,000 题，共 6,000 题。六种结构等权平均后，MC-RAG 为 70.2%，KAG 为 42.7%。
- [约束数量实验](results/table5_cardinality.csv)使用额外构建的 500 道 CPubMed-KG Bridge-Star 问题，每组 100 题。约束从两项增加到六项时，五种常规基线的平均 Hit@1 从 32.2% 降至 24.0%，完整匹配候选数的组均值在 1.02–1.08 之间。

以上数值来自论文。仓库提供汇总表和复算脚本，未随附各方法的逐题预测、均衡抽样 ID 或额外 500 题的原始记录。原始贡献采用 [CC BY 4.0](LICENSE) 许可，源数据仍受各自条款约束。引用信息见[英文主页](README.md#construction-and-citation)。
