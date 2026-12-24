# audiollm4speaker

Official implementation and data construction recipes for our INTERSPEECH 2026 paper: [Adapting Audio Large Language Models for Speaker Verification](https://www.isca-archive.org/interspeech_2026/ren26c_interspeech.pdf).

This repository provides prompt templates, rule-based hard pair sampling strategies, and evaluation scripts for adapting Audio Large Language Models (ALLMs) to both text-independent and text-dependent speaker verification.

# Data Construction & Hard-Pair Mining Recipes

This document details the exact recipes used to construct the **Multi-Dimensional Test Sets** and the **Fine-tuning Dataset** for the paper *"Adapting Audio Large Language Models for Speaker Verification"*.

We designed these recipes to rigorously evaluate Audio Large Language Models (ALLMs) under challenging conditions, moving beyond simple random sampling.

---

## 1. Multi-Dimensional Test Set Construction

To evaluate robustness across specific acoustic and demographic dimensions, we constructed targeted test sets using metadata from public datasets.

**General Sampling Rules:**
* **Balance:** All test sets maintain a strict **1:1 ratio** between Positive (Target) and Negative (Non-Target) pairs.
* **Negative Sampling:** Negative pairs are randomly sampled from different speakers within the same dataset subset.
* **No Overlap:** Speakers in the test sets do not overlap with the training set.

### A. Age Robustness (Source: VoxCeleb1)
We utilize the metadata provided by *VoxCeleb Enrichment* to assess performance on large age gaps.

* **Source Data:** VoxCeleb1 (Dev & Test subsets).
* **Condition:**
    * **Positive Pairs:** Same speaker, same gender, same language, **Age Gap > 10 years**.
    * **Negative Pairs:** Random different speakers.
* **Volume:** 1,500 pairs per category.

### B. Channel & Dialect Robustness (Source: 3D-Speaker)
We leverage the rich metadata of 3D-Speaker to evaluate channel and dialect invariance.

* **Source Data:** 3D-Speaker (Test subset).
* **Dimensions:**
    1.  **Cross-Device:** Positive pairs recorded on different recording devices.
    2.  **Cross-Dialect:** Positive pairs speaking different dialects.
    3.  **Cross-Distance:** Positive pairs recorded at different distances (e.g., near-field vs. far-field).
* **Volume:** 1,500 pairs per dimension.

### C. Duration & Scene Robustness (Source: CN-Celeb)
We use CN-Celeb to test temporal stability and scene invariance in unconstrained environments.

* **Source Data:** CN-Celeb (Test subset).
* **Dimensions:**
    1.  **Duration Robustness:** Pairs filtered into three duration buckets:
        * Short: $(0, 2]$ seconds
        * Medium: $(2, 6]$ seconds
        * Long: $(6, 15]$ seconds
        * **Volume:** 1,000 pairs per duration bucket.
    2.  **Scene Robustness:**
        * **Same Scene:** Positive pairs from the same acoustic environment.
        * **Cross Scene:** Positive pairs from different acoustic environments (e.g., entertainment vs. interview).
        * **Volume:** 1,000 pairs per scene category.

---

## 2. Fine-tuning Dataset Construction (Hard-Pair Mining)

To improve the model's discriminative ability, our fine-tuning dataset is a hybrid of random pairs and "Hard Pairs" mined using the logic above.

* **Source Data:** * VoxCeleb2 (Dev set)
    * 3D-Speaker (Train set)
    * CN-Celeb (Train set)
* **Sampling Strategy:**
    1.  **Random Pairs:** Standard positive/negative pairs sampled randomly to maintain general distribution.
    2.  **Hard-Pair Mining:** We apply the same constraints as the test sets (e.g., cross-device, large age gap) to the training data to explicitly expose the model to difficult examples during LoRA fine-tuning.
* **Balance:** Strict **1:1** Positive/Negative ratio.

---

## 3. Prompting Strategies

For all datasets, audio pairs are formatted using the templates defined in `assets/prompt_templates.json`.

* **Input Format:** Audio waveforms are processed at 16kHz.
* **Verification Logic:**
    * **Separate/Mix Strategy:** The model answers "Yes" (Same Speaker) or "No" (Different Speakers).
    * **Concat Strategy:** The model answers "1" (One Speaker) or "2" (Two Speakers).
 


---

## 4. Dataset Availability

This study utilizes the following publicly available datasets. Please refer to their official repositories for download instructions and licensing terms.

* **VoxCeleb (1 & 2):**
    * **Official Website:** [https://www.robots.ox.ac.uk/~vgg/data/voxceleb/](https://www.robots.ox.ac.uk/~vgg/data/voxceleb/)
    * **Description:** Used for Age Robustness test sets (VoxCeleb1) and base training data (VoxCeleb2).

* **3D-Speaker:**
    * **Repository:** [https://github.com/alibaba-damo-academy/3D-Speaker](https://github.com/alibaba-damo-academy/3D-Speaker)
    * **Dataset:** [https://3dspeaker.github.io/)
    * **Description:** Used for Device, Dialect, and Distance robustness evaluation.

* **CN-Celeb (1 & 2):**
    * **OpenSLR (CN-Celeb1):** [http://openslr.org/82/](http://openslr.org/82/)
    * **OpenSLR (CN-Celeb2):** [http://openslr.org/82/](http://openslr.org/82/)
    * **Description:** Used for Duration and Scene robustness evaluation.

*Note: We strictly follow the usage policies and train/test splits defined by these datasets.*
