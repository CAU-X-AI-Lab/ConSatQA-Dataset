# ConSatQA 多约束事实问答评测基准

[English](README.md) · [数据下载](#数据下载) · [数据集概览](#数据集概览) · [字段说明](docs/schema.md) · [论文主结果](#论文主结果) · [补充实验](#补充实验) · [完整实验表](results/README.md) · [构建与提示词](#构建流程与提示词)

**一个答案能否同时满足问题中的全部条件？系统能否逐项解释证据？** ConSatQA 用于诊断检索增强生成（RAG）系统的联合约束满足能力。基准包含 **283,289 条中英文问答记录**，覆盖 **20 个领域、6 种图结构**，每题包含 **2–6 项显式语义约束**。每条记录都链接到证据子图，多条记录可以共用一张图。没有官方训练集或开发集划分。

## 数据下载

**[在 GitHub Releases 下载全部 283,289 条问答记录](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/tag/v1.0.0)**。全量数据由下方三个 ZIP 组成，也可以按需下载单个子集。仓库和 GitHub 自动生成的源码包仅含 360 条样例。[构建资源包](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/tag/resource-data-v1)用于生成数据，使用问答集时无需下载。

| 子集 | 知识来源 | 语言 | 记录数 |
|---|---|---|---:|
| [ConSatQA-FB](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-FB.zip) | FB15K-237 | 英语 | 176,972 |
| [ConSatQA-CM](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-CM.zip) | CPubMed-KG | 中文 | 93,871 |
| [ConSatQA-UD](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/v1.0.0/ConSatQA-UD.zip) | 从 UltraDomain 构建的 UD-KG | 英语 | 12,446 |

各 ZIP 已包含 `ConSatQA-Dataset/` 顶层目录。解压至仓库的上一级后，从 `data/ConSatQA-*/*/queries/queries.csv` 读取正式记录。`queries/parts/` 保留了来源记录，请避免重复计数。证据和来源路径均相对于图结构目录。每个子集、每种结构都提供了 [20 条样例](samples)，可直接运行[完整示例](README.md#try-a-question)。

[下载说明](downloads.md)中列出各数据包与构建资源。可通过 [Croissant 元数据](consatqa-croissant.json)查看归档文件与字段的对应关系。使用以下命令可直接从论文汇总表复算主要指标，无需下载问答包或调用模型。

```sh
python scripts/analyze_results.py
```

**证据说明。** 每道题都关联一个 GraphML 证据子图。评测前请查阅[数据卡](dataset_card.md#coverage-and-limitations)中医学子集的段落与答案覆盖情况，并报告实际计分的题数。医学子集不可用于临床决策。

<details>
<summary>下载校验、解压命令与 SHA-256 校验值</summary>

从仓库根目录运行以下命令，在解压前按[清单](statistics/archives_manifest.csv)核对文件。ZIP 已包含 `ConSatQA-Dataset/` 顶层目录，解压目标为同名仓库的上一级。若该路径已有同名文件，请另选空目录。

```sh
python scripts/verify_release.py ConSatQA-FB.zip ConSatQA-CM.zip ConSatQA-UD.zip
```

**Windows PowerShell**

```powershell
Expand-Archive -LiteralPath ConSatQA-FB.zip -DestinationPath ..
Expand-Archive -LiteralPath ConSatQA-CM.zip -DestinationPath ..
Expand-Archive -LiteralPath ConSatQA-UD.zip -DestinationPath ..
```

**Linux / macOS**

```sh
unzip ConSatQA-FB.zip -d ..
unzip ConSatQA-CM.zip -d ..
unzip ConSatQA-UD.zip -d ..
```

**SHA-256**

```text
74d40996cc8845eb54939098e3cd299acef7c6a41c56e2f6bf95e7355ea3b054  ConSatQA-FB.zip
f17359f24ec420cb7d3f627487444d1fd8a48d10c544422aff5cf0450b5cab64  ConSatQA-CM.zip
60e0b76905c4aa82342aee1f073e85260833c3452cc479a729f34ff2716957b5  ConSatQA-UD.zip
0ce990e3c00f6dfc682c41303ab67bf25d81cbabb044b6e75cdb38110c8eed87  ConSatQA-Resources.zip
```

末行为单独发布的[构建资源包](https://github.com/CAU-X-AI-Lab/ConSatQA-Dataset/releases/download/resource-data-v1/ConSatQA-Resources.zip)。单独核对某个 ZIP 可使用 PowerShell 的 `Get-FileHash -Algorithm SHA256 ConSatQA-FB.zip` 或 macOS 的 `shasum -a 256 ConSatQA-FB.zip`。

</details>

<details>
<summary>仓库目录、CSV 字段与证据路径</summary>

仓库提供[样例](samples)、[统计](statistics)、[实验表](results)与[脚本](scripts)。解压问答包后得到 `data/`，另行解压构建资源包可得到 `resources/`。三个子集均使用下文列出的六种结构目录。

```text
ConSatQA-Dataset/
  data/
    ConSatQA-FB/
      bridge_star/
        metadata.json
        queries/
          queries.csv
          parts/
        evidence/
    ConSatQA-CM/
    ConSatQA-UD/
  resources/
  samples/
  statistics/
  results/
    supplementary/
  scripts/
    generation/
  docs/
```

从每种结构目录下的 `queries/queries.csv` 读取正式记录。`queries/parts/` 为来源副本，避免重复计数。三个路径字段均以结构目录为基准，ConSatQA-UD 还需保留路径中的领域和批次。例如 `FB_bridge_star_000001` 位于 `data/ConSatQA-FB/bridge_star/queries/queries.csv`，其图证据路径以 `evidence/` 开头。

```csv
id,dataset,domain,structure,query,answer,evidence_graphml,evidence_text,source_file
```

多道题可能共用同一份证据。详见[字段与路径规则](docs/schema.md)、[各子集的证据覆盖情况](dataset_card.md#coverage-and-limitations)和[分结构统计](statistics/structure_statistics.csv)。

</details>

## 示例与部分匹配

[样例 FB_bridge_star_000001](samples/ConSatQA-FB/bridge_star/sample_queries.csv) 要求找出一个实行共和制、加入联合国、参加 2008 年夏季奥运会且在 2012 年夏季奥运会获奖的国家。参考答案为**多米尼加共和国**。只解释政体和联合国成员身份，仍有两项奥运会条件尚未得到说明。可对照[支持段落](samples/ConSatQA-FB/bridge_star/evidence/subgraphs_batch_001_textual_subgraph_0013.txt)和[证据子图](samples/ConSatQA-FB/bridge_star/evidence/subgraphs_batch_001_textual_subgraph_0013.graphml)逐项核验。

<details>
<summary>运行完整 Python 示例</summary>

```python
import csv
from pathlib import Path
from xml.etree import ElementTree

folder = Path("samples/ConSatQA-FB/bridge_star")
with (folder / "sample_queries.csv").open(encoding="utf-8", newline="") as stream:
    row = next(csv.DictReader(stream))

print(row["id"], row["query"])
print(row["answer"])
print((folder / row["evidence_text"]).read_text(encoding="utf-8"))
graph = ElementTree.parse(folder / row["evidence_graphml"])
print("Evidence edges:", len(graph.findall(".//{*}edge")))
```

</details>

部分匹配指候选实体满足至少一项约束，但未满足全部约束。标记为 Bridge-Star 的记录共 270,304 条（**95.42%**），其余五种结构共 12,985 条。论文图 1 中，镁和锌都与骨形成、甲状腺健康有关。只有镁还同时与激素代谢和骨相关，因此在该图中只有镁满足全部条件。

<p align="center"><img src="docs/assets/bridge_star.png" width="530" alt="镁和锌之间的共享条件及区分条件"></p>

<details>
<summary>示例：如何将自然语言问题拆成显式约束</summary>

论文引言中的食物问题要求**同一种食物**满足四项条件。第三项把钙和它对骨骼健康的作用合在一起判断。

| 条件 | 解释需要说明的内容 |
|---|---|
| 1. 蛋白质 | 这种食物富含蛋白质。 |
| 2. 维生素 D | 这种食物含有维生素 D。 |
| 3. 钙与骨骼健康 | 这种食物提供有助于骨骼健康的钙。 |
| 4. 体重管理 | 这种食物有助于体重管理。 |

即使答案正确，若解释只提及前两项，约束覆盖率也只有 2/4。

</details>

## 数据集概览

189,418 条英文记录和 93,871 条中文记录覆盖通用知识、医学和 UltraDomain 的 18 个领域。ConSatQA-UD 中最小的烹饪领域有 129 题，最大的哲学领域有 1,957 题。跨子集比较时，语言、知识来源和图结构均可能影响结果。

<details>
<summary>表 1｜子集统计与 20 个领域的样本分布</summary>

| 子集 | 来源 | 语言 | 记录数 | 平均约束数 | 平均实体数 | 平均证据三元组数 |
|---|---|---|---:|---:|---:|---:|
| ConSatQA-FB | FB15K-237 | 英语 | 176,972 | 3.4 | 5.4 | 6.2 |
| ConSatQA-UD | UltraDomain via UD-KG | 英语 | 12,446 | 3.8 | 4.7 | 7.1 |
| ConSatQA-CM | CPubMed-KG | 中文 | 93,871 | 4.1 | 6.1 | 9.6 |
| **合计** | | | **283,289** | **3.5** | **5.6** | **7.4** |

均值见论文[表 1](results/table1_subsets.csv)，统计口径见[数据卡](dataset_card.md#composition)。GraphML 的边包括上下文关系，边数不能直接表示显式语义约束数。

<p align="center"><img src="docs/assets/domain_distribution.png" width="660" alt="三个子集和 ConSatQA-UD 的 18 个领域题量"></p>

[各领域题量](statistics/domain_statistics.csv) · [各子集文件数](statistics/overall_statistics.csv)

</details>

<details>
<summary>六种图结构示例与各子集题量</summary>

**单边**对应一条事实关系，**路径**按顺序串联条件，**一跳星形**让多个条件直接指向中心，**两跳星形**通过中间节点延伸分支，**环形**构成闭合关系链。**Bridge-Star** 让两个候选实体共享部分邻居，再通过目标特有的证据区分二者。

<p align="center"><img src="docs/assets/structure_examples.png" width="750" alt="红色箭头指向六种图结构中的答案目标"></p>

| 结构 | 目录 | ConSatQA-FB | ConSatQA-CM | ConSatQA-UD | 合计 |
|---|---|---:|---:|---:|---:|
| Bridge-Star | `bridge_star` | 172,000 | 90,000 | 8,304 | 270,304 |
| Single edge | `single_edge` | 972 | 1,000 | 1,000 | 2,972 |
| Path | `path_4` | 1,000 | 1,000 | 1,000 | 3,000 |
| One-hop star | `star_1hop` | 1,000 | 1,000 | 1,000 | 3,000 |
| Two-hop star | `star_2hop` | 1,000 | 94 | 1,000 | 2,094 |
| Cycle | `cycle` | 1,000 | 777 | 142 | 1,919 |

[分子集、分结构统计](statistics/structure_statistics.csv)

</details>

### 约束数量与人工验证

**答案唯一率（AUR）** 衡量在底层图中恰好只有一个实体满足全部显式条件的问题占比。两项约束时为 96.3%，六项时为 99.7%。

<details>
<summary>表 2｜约束数量分布与答案唯一率</summary>

| 显式约束数 | 问题占比 | 平均实体数 | AUR |
|---:|---:|---:|---:|
| 2 | 28.1% | 4.1 | 96.3% |
| 3 | 26.9% | 5.2 | 97.5% |
| 4 | 23.7% | 6.4 | 97.9% |
| 5 | 14.5% | 7.3 | 98.8% |
| 6 | 6.8% | 8.1 | 99.7% |

[表 2](results/table2_constraints.csv)按语义约束数分组。公开 CSV 有结构标签，未提供逐题约束数。计算 AUR 需要在底层图中检验符合条件的候选实体。

</details>

三名专家审核了 **2,000 道随机抽取的问题**。按题统计，依据证据可回答的比例与全部显式约束均有依据的比例各为 98.2%。两项指标分别统计。流畅度均值为 **4.65/5**，歧义率为 **1.8%**，Fleiss’ **κ = 0.81**。标注者均自愿参加并知情同意，研究未收集标注者的个人信息或敏感信息。

在 2,000 道题中，有 **3 道**存在其他有效答案。移除某项条件后，**4.7%** 的受审问题仍有相同的唯一答案。即使一个条件对确定答案是冗余的，解释仍需覆盖这项条件。

## 评测与分析

同一子集内，各 RAG 系统使用相同的问题和共享的支持段落语料库。推理阶段不提供金标准答案、参考子图、结构标签和问题到段落的映射。论文将系统分为三类。

- **无检索基线**使用 GPT 5.6-sol，仅依靠模型的参数知识作答。
- **五种通用 RAG 基线**包括 NaiveRAG、RAPTOR、GraphRAG、KAG 和 LightRAG，分别取各自检索结果的前五项。
- **约束感知参考系统 SG-RAG** 将问题约束表示为图，从共享段落语料构建自己的知识图，并检索匹配的子图作为证据，用于研究显式约束建模的作用。

Hit@1 检查首个答案是否与参考答案匹配，是联合约束满足情况的间接指标。对每个系统和子集，将精确率 P 和召回率 R 转为 0–1 范围的小数，再计算 **F1 = 2PR/(P + R)**，结果保留两位小数。解释质量得分 Emp.S 将逻辑连贯性（0–2）与正确覆盖的显式约束比例（0–1）相加。

<details>
<summary>评测配置、Emp.S 计算示例与人工评分相关性</summary>

所有系统均未在 ConSatQA 上训练。主实验使用 GPT 5.6-sol 和固定的生成提示词，运行环境为 Ubuntu 22.04 和 RTX 4060 GPU。

**Emp.S = L + C<sub>sat</sub> / C<sub>all</sub>**（公式 1）。标准化评分提示词给出 0–2 分的逻辑连贯性得分 *L*。覆盖率为正确解释的条件数除以显式条件总数。以图 1 为例，两个回答都将镁排在首位，Hit@1 均为 1。若解释分别正确覆盖 2/4 和 4/4 项约束，且逻辑连贯性得分相同，则 Emp.S 相差 0.5 分，满分为 3 分。在 1,000 道抽样问题上，Emp.S 与人工评分的 Spearman 相关系数为 **ρ = 0.91**（*p* < 10⁻⁶）。

[评测说明与复现范围](results/README.md#reproducibility-boundary)列出了未随附的逐题预测及抽样 ID。报告新实验时请注明排除规则、答案规范化、检索设置和实际样本数。

</details>

## 论文主结果

[全量主表](#全量评测) · [结构均衡评测](#结构均衡评测) · [约束数量实验](#约束数量与表现) · [稳健性分析](#稳健性分析)

### 全量评测

论文主评测覆盖 **283,289 条问答记录**。核验解释时，先从问题中识别显式约束，再在参考子图中找到逐项支持的事实三元组，检查生成解释是否正确覆盖这些约束。

在 **ConSatQA-UD** 上，GraphRAG 和 LightRAG 的 Hit@1 接近（18.9% 和 18.5%），F1 保留两位小数后均为 0.17，Emp.S 却分别为 1.21 和 0.82。在 **ConSatQA-FB** 上，RAPTOR 的 Hit@1 高于 KAG（43.6% 对 41.0%），Emp.S 则低于 KAG（0.15 对 1.13）。仅按答案准确率排序会掩盖解释质量的差异。

<p align="center"><img src="docs/assets/table3_comparison.png" width="835" alt="表 3 中 UD 上 GraphRAG 与 LightRAG 的 F1 舍入后相同，FB 上 RAPTOR 与 KAG 按两项指标排序时名次反转。"></p>

| 方法 | ConSatQA-FB Hit@1 | ConSatQA-CM Hit@1 | ConSatQA-UD Hit@1 |
|---|---:|---:|---:|
| GPT 5.6-sol（无检索） | 18.9% | 7.1% | 11.1% |
| NaiveRAG | 16.7% | 15.2% | 16.4% |
| RAPTOR | 43.6% | 10.0% | 11.7% |
| GraphRAG | 33.1% | 21.4% | 18.9% |
| KAG | 41.0% | 30.3% | 25.8% |
| LightRAG | 21.3% | 15.3% | 18.5% |
| SG-RAG | **83.5%** | **62.7%** | **62.4%** |

#### 表 3｜三个子集的 Hit@1、Precision、Recall、F1 与 Emp.S

[下载表 3](results/table3_main.csv)。首行为无检索的 GPT 5.6-sol。Hit@1、Precision、Recall 用百分数表示，F1 取值 0–1，Emp.S 取值 0–3。

**ConSatQA-FB**

| 方法 | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 18.9% | 20.8% | 20.2% | 0.20 | 0.44 |
| NaiveRAG | 16.7% | 15.5% | 17.1% | 0.16 | 0.83 |
| RAPTOR | 43.6% | 42.6% | 44.1% | 0.43 | 0.15 |
| GraphRAG | 33.1% | 30.7% | 33.6% | 0.32 | 1.44 |
| KAG | 41.0% | 40.9% | 41.7% | 0.41 | 1.13 |
| LightRAG | 21.3% | 22.0% | 22.1% | 0.22 | 0.96 |
| SG-RAG | 83.5% | 83.6% | 83.6% | 0.84 | 1.89 |

**ConSatQA-CM**

| 方法 | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 7.1% | 17.2% | 7.1% | 0.10 | 0.20 |
| NaiveRAG | 15.2% | 9.3% | 18.4% | 0.12 | 0.59 |
| RAPTOR | 10.0% | 9.5% | 11.6% | 0.10 | 0.11 |
| GraphRAG | 21.4% | 14.7% | 22.7% | 0.18 | 1.11 |
| KAG | 30.3% | 30.4% | 30.9% | 0.31 | 1.51 |
| LightRAG | 15.3% | 9.4% | 17.2% | 0.12 | 0.76 |
| SG-RAG | 62.7% | 62.3% | 62.9% | 0.63 | 1.65 |

**ConSatQA-UD**

| 方法 | Hit@1 | Precision | Recall | F1 | Emp.S |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT 5.6-sol | 11.1% | 9.4% | 12.3% | 0.11 | 0.29 |
| NaiveRAG | 16.4% | 14.3% | 17.5% | 0.16 | 0.70 |
| RAPTOR | 11.7% | 10.7% | 12.3% | 0.11 | 0.14 |
| GraphRAG | 18.9% | 14.6% | 20.1% | 0.17 | 1.21 |
| KAG | 25.8% | 26.1% | 26.7% | 0.26 | 1.31 |
| LightRAG | 18.5% | 16.2% | 18.9% | 0.17 | 0.82 |
| SG-RAG | 62.4% | 66.1% | 66.2% | 0.66 | 1.63 |

在五种通用 RAG 基线中，RAPTOR 在 ConSatQA-FB 的 Hit@1 最高，KAG 在 ConSatQA-CM 和 ConSatQA-UD 的 Hit@1 最高。SG-RAG 在三个子集上的 Hit@1 和 Emp.S 均为表内最高。

表 3 比较 **7 个系统**，表 4 和表 5 评测 **6 个 RAG 系统**。表 5 的平均 Hit@1 仅对 **5 种通用 RAG 基线**等权计算。

### 结构均衡评测

Bridge-Star 占全量题目的 95.42%。[表 4](results/table4_structure.csv)从每种结构抽取 1,000 题，**共 6,000 题**，让六种结构具有相同权重。表中为 Hit@1，末列对六种结构等权取平均。

| 方法 | 单边 | 路径 | 一跳星形 | 两跳星形 | 环形 | Bridge-Star | 宏平均 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 80.0% | 17.7% | 16.2% | 15.3% | 14.4% | 16.0% | 26.6% |
| RAPTOR | 59.8% | 10.9% | 9.9% | 10.7% | 9.5% | 26.1% | 21.2% |
| GraphRAG | 84.2% | 26.4% | 23.1% | 25.0% | 22.8% | 24.5% | 34.3% |
| KAG | 85.1% | 36.5% | 34.8% | 33.1% | 35.3% | 31.4% | 42.7% |
| LightRAG | 87.3% | 16.9% | 19.1% | 16.0% | 17.4% | 18.3% | 29.2% |
| SG-RAG | 88.5% | 72.3% | 61.9% | 61.7% | 62.0% | 74.9% | 70.2% |

LightRAG 在单边题上领先 KAG（87.3% 对 85.1%），在 Bridge-Star 题上则落后（18.3% 对 31.4%）。SG-RAG 与 KAG 的宏平均 Hit@1 分别为 **70.2%** 和 **42.7%**。SG-RAG 与 KAG 的 Hit@1 差距从单边题的 **3.4 个百分点**（88.5% 对 85.1%）扩大到 Bridge-Star 题的 **43.5 个百分点**（74.9% 对 31.4%）。其余四种结构的差距为 26.7–35.8 个百分点。

### 约束数量与表现

[表 5](results/table5_cardinality.csv)使用 CPubMed-KG **额外构建的 500 道 Bridge-Star 问题**，每组 100 题，不计入全量的 283,289 条问答记录。每题有一项目标特有条件及一至五项共享条件。首行统计完整图中满足所有条件的同类型实体数量均值，其余各行为 Hit@1。

| 指标或方法 | 2 项 | 3 项 | 4 项 | 5 项 | 6 项 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 完整匹配候选数均值 | 1.07 | 1.08 | 1.03 | 1.02 | 1.02 |
| NaiveRAG | 26% | 20% | 17% | 16% | 13% |
| RAPTOR | 31% | 31% | 30% | 30% | 29% |
| GraphRAG | 33% | 33% | 32% | 28% | 26% |
| KAG | 36% | 37% | 34% | 31% | 30% |
| LightRAG | 35% | 34% | 29% | 21% | 22% |
| SG-RAG | 70% | 67% | 68% | 63% | 63% |
| 五种通用基线均值 | 32.2% | 31.0% | 28.4% | 25.2% | 24.0% |

SG-RAG 在各组的 Hit@1 均最高，六约束组为 63%，低于两约束组的 70%。约束数从两项增加至六项时，五种通用 RAG 方法的平均 Hit@1 从 **32.2% 降至 24.0%**。各组完整匹配的候选数均值为 1.02–1.08。下方矩阵统计满足所选约束的候选数，其中包括满足全部约束的实体。

#### 部分约束下的候选数矩阵

每个约束数组有 100 道额外构造的 CPubMed-KG 问题。在完整图中统计满足所选条件的同类型实体数。对每道题先遍历相同大小的约束组合并取平均，再对组内问题取平均。对角线对应表 5 的完整匹配候选数。横线表示应用的条件数超过该组总数。

| 总约束数 | 应用 1 项 | 应用 2 项 | 应用 3 项 | 应用 4 项 | 应用 5 项 | 应用 6 项 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1,760.55 | 1.07 | — | — | — | — |
| 3 | 1,593.41 | 80.25 | 1.08 | — | — | — |
| 4 | 1,295.73 | 100.25 | 23.55 | 1.03 | — | — |
| 5 | 1,241.16 | 93.34 | 19.95 | 2.26 | 1.02 | — |
| 6 | 1,826.33 | 109.37 | 26.38 | 5.23 | 1.17 | 1.02 |

在同一组六约束问题中，应用两项、四项和全部六项条件后，候选数均值依次为 109.37、5.23 和 1.02。首行的 1.07 来自另一组只有两项约束的问题。 [下载 CSV](results/supplementary/partial_candidates.csv)

### 稳健性分析

论文在 **1,000 道抽样问题**上固定各方法的检索证据和提示词，更换五种生成器后，NaiveRAG、GraphRAG、LightRAG、SG-RAG 的相对排名保持一致。检索预算从 5 提至 10 时，通用方法的 Hit@1 提高 **0.2–0.7 个百分点**。SG-RAG 通过子图匹配检索，没有固定的 top-k 预算，因此未参加预算比较。

## 补充实验

[集中查看八张补充表及 CSV](results/supplementary/README.md)。部分约束矩阵已放在表 5 下方，其余七项可在本页直接展开。

各项补充实验采用各自的评测设置。请在同一张表内比较系统表现。生成器和检索预算实验使用 1,000 道抽样问题。表 3 的主评测使用 GPT 5.6-sol，补充实验的分数不计入论文表 3–5 的均值。

<details>
<summary>生成器敏感性｜五种生成器的 Hit@1</summary>

在 1,000 道抽样问题上，每种方法固定各自的检索证据与提示词，仅更换生成器。表中为 Hit@1。

| 方法 | GPT-5.1 | GPT-4o-mini | GLM-4-Flash | Gemini-2.5 | Qwen-3 |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 15.0% | 15.5% | 14.5% | 15.1% | 14.5% |
| GraphRAG | 35.6% | 36.3% | 33.2% | 34.7% | 33.8% |
| LightRAG | 25.2% | 26.8% | 25.7% | 24.5% | 25.0% |
| SG-RAG | 77.1% | 76.2% | 75.9% | 76.6% | 75.3% |

五种生成器下，四种方法的排名保持一致。GraphRAG 在这组样本上的 Hit@1 介于 33.2% 和 36.3% 之间。 [下载 CSV](results/supplementary/generators.csv)

</details>

<details>
<summary>检索预算｜四档检索预算的 Hit@1</summary>

同一组 1,000 道题使用 GPT-5.1，各方法按各自的检索单元取前 *k* 项。表中为 Hit@1，末列为 *k* 从 5 增至 10 的变化，单位为百分点。

| 方法 | k=1 | k=3 | k=5 | k=10 | 增幅 |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 10.2% | 13.2% | 15.0% | 15.4% | +0.4 |
| RAPTOR | 10.1% | 10.5% | 10.5% | 10.7% | +0.2 |
| GraphRAG | 31.6% | 34.9% | 35.6% | 35.8% | +0.2 |
| KAG | 30.1% | 32.1% | 33.4% | 34.1% | +0.7 |
| LightRAG | 24.9% | 25.3% | 25.2% | 25.7% | +0.5 |

五种方法的增幅为 0.2–0.7 个百分点，其中 KAG 增幅最大。子图匹配方法没有固定的 top-k 预算，因此未列入。 [下载 CSV](results/supplementary/retrieval_budget.csv)

</details>

<details>
<summary>图结构扰动｜三档图编辑距离的 Hit@1</summary>

在 1,000 道题上，按图编辑距离（GED）设置三档扰动，报告 Hit@1。这里的自变量是图结构改动程度，表 5 的自变量是问题约束数量。

| 方法 | GED 1 | GED 2 | GED 3 |
| --- | ---: | ---: | ---: |
| GraphRAG | 25.9% | 23.6% | 23.2% |
| LightRAG | 15.2% | 14.0% | 13.3% |
| SubgraphRAG | 33.1% | 31.9% | 31.6% |
| HyperGraphRAG | 29.1% | 27.5% | 26.3% |
| SG-RAG | 80.0% | 79.2% | 43.3% |

SG-RAG 从 GED 1 的 80.0% 变为 GED 2 的 79.2%，到 GED 3 降至 43.3%。SubgraphRAG 从 GED 1 的 33.1% 降至 GED 3 的 31.6%。 [下载 CSV](results/supplementary/graph_perturbations.csv)

</details>

<details>
<summary>低频领域｜五个低频领域的 Hit@1</summary>

表中给出 ConSatQA-UD 中样本量最少的五个领域的 Hit@1，括号中为题数。表中的 Law 对应发布文件中的 `legal`。

| 方法 | 烹饪 (129) | 生物 (161) | 艺术 (223) | 音乐 (285) | 法律 (307) |
| --- | ---: | ---: | ---: | ---: | ---: |
| NaiveRAG | 14.4% | 15.1% | 14.8% | 14.3% | 15.1% |
| RAPTOR | 12.5% | 12.2% | 10.8% | 13.1% | 11.6% |
| GraphRAG | 20.0% | 19.2% | 19.1% | 18.8% | 17.9% |
| KAG | 26.9% | 26.0% | 29.4% | 29.8% | 27.5% |
| LightRAG | 21.8% | 18.4% | 24.3% | 19.3% | 21.6% |
| SG-RAG | 63.1% | 64.9% | 64.0% | 62.7% | 64.5% |

五个领域共 1,105 题。KAG 在各领域均领先其余四种通用基线，Hit@1 为 26.0%–29.8%。 [下载 CSV](results/supplementary/low_frequency_domains.csv)

</details>

<details>
<summary>在线延迟｜十种方法的端到端耗时</summary>

按四、五、六项约束报告端到端耗时，涵盖问题解析、检索、适用时的子图组装以及答案生成。结果受设备和配置影响。

| 方法 | 4 项约束（秒） | 5 项约束（秒） | 6 项约束（秒） |
| --- | ---: | ---: | ---: |
| NaiveRAG | 10.56 | 10.59 | 10.41 |
| RAPTOR | 4.20 | 4.18 | 4.52 |
| GraphRAG | 16.95 | 17.77 | 17.65 |
| LightRAG | 8.94 | 9.48 | 9.56 |
| SubgraphRAG | 17.42 | 17.95 | 18.21 |
| HyperGraphRAG | 17.93 | 18.10 | 18.54 |
| LinearRAG | 7.36 | 7.74 | 7.92 |
| DyPRAG | 11.86 | 11.34 | 11.71 |
| KAG | 13.15 | 13.92 | 14.38 |
| SG-RAG | 10.31 | 11.00 | 10.99 |

三个约束数量下，RAPTOR 的延迟均最低，介于 4.18 和 4.52 秒之间。SG-RAG 的记录范围为 10.31–11.00 秒。 [下载 CSV](results/supplementary/online_latency.csv)

</details>

<details>
<summary>离线索引耗时｜各知识来源的建索引时间</summary>

按知识来源列出一次性建索引耗时，单位为小时。FB、CM 分别对应 ConSatQA-FB 和 ConSatQA-CM 的知识来源，UltraDomain 为 ConSatQA-UD 的源文本。

| 来源 | GraphRAG | LightRAG | SG-RAG |
| --- | ---: | ---: | ---: |
| FB | 10 | 13 | 14 |
| UltraDomain | 21 | 23 | 28 |
| CM | 8 | 10 | 11 |

与 LightRAG 相比，SG-RAG 在 FB、UltraDomain、CM 上分别多用 1、5、1 小时。该开销与逐题在线延迟分开统计。 [下载 CSV](results/supplementary/offline_indexing.csv)

</details>

<details>
<summary>外部基准 Natural Questions｜外部数据集 Hit@1</summary>

该外部实验使用 Natural Questions 数据集及其独立评测设置。结果仅用于表内对比，不计入 ConSatQA 的均值。

| 方法 | Hit@1 |
| --- | ---: |
| NaiveRAG | 79.51% |
| GraphRAG | 85.92% |
| LightRAG | 88.41% |
| SG-RAG | 89.33% |

在这一外部基准上，SG-RAG 与 LightRAG 的 Hit@1 相差 0.92 个百分点。 [下载 CSV](results/supplementary/natural_questions.csv)

</details>

## 构建流程与提示词

1. **提取图结构。** 对 ConSatQA-UD，先用语言模型从 UltraDomain 文本中抽取实体关系三元组。构造 Bridge-Star 时，选择两个类型相同、度数较高且不直接相邻的核心节点及其一跳邻域。两个节点至少共享一个邻居。
2. **选择约束。** 隐藏目标实体。共享条件使两个核心节点都成为合理候选，目标特有条件用来区分两者。[答案唯一率](#约束数量与人工验证)衡量底层图中只有一个实体满足全部条件的问题比例。
3. **生成问题。** 论文使用 GPT 5.6-sol 和固定提示词模板将所有选定条件转述为自然语言问题，问题中不出现目标实体名称。

[ConSatQA-FB](scripts/generation/generate_fb_multi_structure_qa.py)、[ConSatQA-CM](scripts/generation/generate_cm_multi_structure_qa.py) 和 [ConSatQA-UD](scripts/generation/generate_ud_multi_structure_qa.py) 的生成脚本覆盖五种补充结构。有关输入、依赖及 [FB 额外生成步骤](scripts/generation/regenerate_fb_single_cycle_diverse_qa.py)，请参阅[构建说明](docs/construction.md)。使用论文中的生成模型时，请明确指定 `--model gpt-5.6-sol`。辅助脚本默认使用 `gpt-4o-mini`。对于 Bridge-Star，仓库提供示例与模板，尚未提供完整提取程序。下列[英文模板](docs/prompts.md)展示构建阶段如何使用目标实体，并在生成的问题中隐藏答案。

<details>
<summary>提取结构化证据子图</summary>

```text
Graph: G = (V, E)
Node fields: node_id, label, type, optional_description
Edge fields: source, target, relation_label, optional_relation_description
Candidate structure type: {STRUCTURE_TYPE}
Target sample count: {N}
Minimum constraints: {MIN_CONSTRAINTS}
Maximum constraints: {MAX_CONSTRAINTS}

You are constructing structure-grounded evidence subgraphs for a multi-constraint QA benchmark.

Given a knowledge graph and a requested structure type, extract compact subgraphs that satisfy all requirements below.

Structure types:
1. single_edge:
   Select one factual edge (u, r, v). The answer is one endpoint, and the other endpoint and the relation provide the visible clues.

2. path_4:
   Select a four-node simple path v1 - v2 - v3 - v4. The answer must be an internal node whose identity can be determined only by combining the ordered path constraints. Preserve edge order.

3. star_1hop:
   Select a center node c and at least two one-hop neighbors. The answer is c. Each neighbor-relation pair must act as an independent constraint on c.

4. star_2hop:
   Select a center node c and at least two two-hop branches c - b_i - l_i. The answer is c. Each branch must contribute a hierarchical constraint through both b_i and l_i.

5. cycle:
   Select a simple cycle with 4 to 6 nodes. Hide one node as the answer. The remaining nodes and edge relations must form a closed relational dependency that determines the missing node.

6. bridge_star:
   Select exactly two non-adjacent, high-degree core candidates of the same type that share bridge neighbors, then choose one target core c*. The evidence subgraph must include:
   - target core c*
   - shared bridge neighbors that also connect to competing same-type cores
   - unique neighbors or relations that distinguish c* from the competing cores
   The answer is c*. Shared bridge neighbors create ambiguity; unique neighbors resolve it.

Hard constraints:
1. The extracted subgraph must be connected.
2. The answer node must be unique within the original graph under the visible constraints.
3. Use 2 to 6 explicit semantic constraints whenever possible.
4. Keep the evidence compact: include only nodes and edges needed for answer uniqueness, plus minimal bridge evidence for ambiguity checking.
5. Do not include the answer label in the question shown to the evaluated system.
6. Avoid degenerate samples where one constraint alone identifies the answer unless the requested type is single_edge.
7. Prefer relation descriptions that are understandable as natural-language constraints.
8. Remove duplicate, near-identical, self-loop, noisy, or type-only edges.
9. Preserve all node labels and relation labels exactly as they appear in the source graph.
10. For bridge_star, include at least one shared bridge constraint and at least one target-specific distinguishing constraint.

For each accepted subgraph, return JSON only:
{
  "structure_type": "{STRUCTURE_TYPE}",
  "answer_node_id": "...",
  "answer_label": "...",
  "visible_nodes": [
    {"node_id": "...", "label": "...", "type": "...", "role": "constraint|bridge|competitor|intermediate"}
  ],
  "hidden_nodes": [
    {"node_id": "...", "label": "...", "type": "...", "role": "answer"}
  ],
  "edges": [
    {"source": "...", "target": "...", "relation": "...", "description": "..."}
  ],
  "constraints": [
    {"text": "natural-language constraint without revealing the answer", "supporting_edge_ids": ["..."]}
  ],
  "uniqueness_check": {
    "candidate_answer_type": "...",
    "num_matching_candidates": 1,
    "rejected_competitors": ["..."],
    "reason": "why the visible constraints uniquely identify the answer"
  }
}
```

</details>

<details>
<summary>生成自然语言问题</summary>

```text
You are a natural-language QA construction assistant.
Rewrite the provided structure-grounded evidence into one fluent human question.

Input:
Domain: {DOMAIN}
Language: {LANGUAGE}
Structure type: {STRUCTURE_TYPE}
Gold answer: {ANSWER}
Entities that must appear verbatim in the question: {REQUIRED_ENTITIES}
Structure-specific requirement: {STRUCTURE_GUIDANCE}
Readable relation constraints: {RELATION_CONSTRAINTS}
Evidence triples: {TRIPLES}

Hard rules:
1. Return JSON only.
2. Generate exactly one natural-language question.
3. The question must have exactly one entity answer, and that answer must be {ANSWER}.
4. The question must not contain {ANSWER}.
5. Every entity in {REQUIRED_ENTITIES} must appear verbatim in the question.
6. Express all relation constraints needed to identify the answer; do not omit a main constraint.
7. Do not add facts, background knowledge, synonyms, dates, types, or relations that are not supported by the evidence.
8. Do not ask for a list, multiple answers, comparison, explanation, advice, or a yes/no judgment.
9. Do not use graph-construction terms such as path, star, center node, two-hop, cycle, loop, graph, triple, evidence, subgraph, entity, constraint set, or shared bridge.
10. Avoid vague wording such as "associated with", "related to", "connected to", "linked to", "corresponds to", "what does this indicate", "the answer", or "the entity"; verbalize the concrete relation meaning instead.
11. Prefer a plain, answer-directed question over stylistic variety.
12. The question should read like a person asking about a real fact, clinical case, domain fact, or knowledge lookup, not like a database query.

Structure-specific rules:
1. single_edge:
   Ask for one endpoint using the other endpoint and the relation as the visible clue.
2. path_4:
   Preserve the ordered dependency among path nodes. The question must make the intermediate relational chain clear.
3. star_1hop:
   Use every branch as a parallel condition that jointly identifies the hidden center answer.
4. star_2hop:
   Use every two-hop branch as a hierarchical condition; do not ask about an intermediate or leaf node.
5. cycle:
   Use a stable chain style that states each visible cycle relation in order, then asks for the missing/shared answer entity.
6. bridge_star:
   Mention both target-specific distinguishing constraints and shared bridge context. The shared bridge context alone must not be enough to answer the question; the distinguishing constraints must resolve ambiguity.

Output format:
{
  "query": "...",
  "answer": "{ANSWER}",
  "used_evidence_indices": [1, 2, 3]
}
```

</details>

<details>
<summary>生成 Bridge-Star 问题</summary>

```text
Generate one fluent question from a Bridge-Star evidence subgraph.

Gold answer: {ANSWER}
Answer type: {CORE_TYPE}
Required visible entities: {REQUIRED_ENTITIES}
Target-specific distinguishing constraints:
{UNIQUE_DESC}
Shared bridge context:
{COMMON_DESC}
Readable evidence triples:
{TRIPLES}

Requirements:
1. The question must ask for exactly one {CORE_TYPE}.
2. The answer must be {ANSWER}, but {ANSWER} must not appear in the question.
3. Include every required visible entity verbatim.
4. Express both the target-specific distinguishing constraints and the shared bridge context.
5. The shared bridge context should create the natural setting or ambiguity, while the distinguishing constraints should identify the answer.
6. Do not use graph terms such as bridge, core node, shared neighbor, unique neighbor, subgraph, edge, triple, or evidence.
7. Do not ask for a list, explanation, comparison, or yes/no answer.
8. Return only JSON.

Output:
{
  "query": "...",
  "answer": "{ANSWER}",
  "used_evidence_indices": [1, 2, 3]
}
```

</details>

## 引用与许可

仓库提供汇总表和复算脚本，未随附各方法的逐题预测、均衡抽样 ID 或额外 500 题的原始记录。自动生成的问题可能与真实搜索请求存在差异，适用于受控的事实问答评测。原始贡献采用 [CC BY 4.0](LICENSE) 许可，源数据仍受各自条款约束。引用信息见[英文主页](README.md#citation-and-license)。
