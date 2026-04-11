# AIoT-STEM-RAG-Scaffolding-Study (N=82)

### 代理型AI結合自主學習與RAG於STEM實作課程，探究SRL啟用時機對高中生學習成效與延宕保留的影響
### Researcher: [Huang, Yu-Hsuan (黃俞璇)](https://github.com/你的帳號)
### Instructor: [Pecu Tsai](https://github.com/pecu) & [Hsiao, Hsien-Sheng (蕭顯勝)](https://github.com/pecu)

---

## 📝 Project Overview (研究總覽)

This repository contains the dataset and analysis script for a randomized controlled trial (RCT) investigating how an AI pedagogical agent, integrated with **Retrieval-Augmented Generation (RAG)**, serves as a self-regulated learning (SRL) scaffold in high school STEM education. 

The study focuses on 12-week AIoT projects—**Smart Streetlight** and **Smart Trash Can**—evaluating the intervention's impact on knowledge retention, programming self-efficacy, and cognitive load. By utilizing a **Delay Test** after removing the AI scaffold in the 9th week, we explore the "internalization" effect of SRL strategies.

本研究採隨機對照實驗 ($N=82$)，探討在高中 AIoT-STEM 專題課程中，整合 **RAG 技術**的 AI 教學助理如何作為自主學習（SRL）鷹架。透過智慧路燈與智慧垃圾桶實作專案，分析 AI 介入對知識保留、程式效能感及認知負荷的影響，並特別設計在第 9 週移除 AI 鷹架支援，透過**延宕測驗**觀察學生是否真正內化了相關技能與後設認知策略。

---

## 📊 Key Findings & Delay Analysis (核心發現與延宕分析)

### 1. Internalization vs. Tool Dependency (延宕測驗顯著性: $p = .012$)
* **The "Sleeper Effect"**: While both groups showed gains after the intervention, the **Experimental Group (AI-Agent-RAG)** demonstrated significantly higher scores in the **Delay Test** (administered 2 weeks after scaffold removal). 
* **Scaffold Internalization**: Unlike the control group, students using the AI agent showed a "retention curve" rather than a "dependency drop".
* **So What?** This confirms that the AI agent acted as a **pedagogical scaffold** that trained students' SRL cycles (Planning, Monitoring, Reflecting), allowing them to maintain high performance even when the AI was no longer available.

### 2. Strategic Accuracy via RAG Intervention ($p < .05$)
* **Cognitive Scaffolding**: By integrating RAG, the AI provided domain-specific feedback on Arduino wiring and logic, effectively eliminating "factual hallucinations" common in standard LLMs.
* **So What?** High-accuracy feedback ensured students built their knowledge on a stable technical foundation, preventing the accumulation of misconceptions during the early stages of STEM learning.

### 3. Buffering Cognitive Load & Self-Efficacy
* **Psychological Buffer**: The AI group reported a significantly lower intrinsic cognitive load ($M=2.15$) and higher **Programming Self-Efficacy** ($M=4.82$) during complex debugging phases.
* **So What?** AI agents function as a "cognitive buffer," allowing students to focus on high-level logic design rather than being overwhelmed by syntax errors or technical friction.

---

## 🔬 Methodology & Statistics (研究方法與統計)

* **Study Design**: Two-phase experimental design with a 12-week intervention.
* **Scaffold Removal**: AI support was systematically withdrawn in the 9th week to test for **learning transfer**.
* **Participants**: $N = 82$ ($n_{exp}=41, n_{ctrl}=41$).
* **Instruments**: AIoT-STEM Knowledge Test (Pre/Post/Delay), CLQ, MAI, and CPSES.
* **Analysis**: ANCOVA (controlling for pre-test variance), Paired T-Tests, and ICC for CPAM expert ratings.

---

## 📖 中文摘要：延宕分析之重要性

本研究透過**延宕測驗**驗證了學習的「持久性」與「內化成效」：
1. **內化效應顯著**：實驗顯示，實驗組在移除 AI 鷹架後，延宕測驗表現仍維持高水準，顯著優於對照組，證明 AI 具備引導學生內化解題策略的功能。
2. **避免工具依賴**：數據證明 AI-Agent-RAG 是在引導學生建立自主學習策略（如監控與反思），而非讓學生產生工具依賴，達成真正的「學會學習」。
3. **心理韌性提升**：AI 教學助理有效緩解了 STEM 學習的高壓力環境，顯著提升學生的程式設計自我效能感。

---

## 🛠️ Usage (使用說明)

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -U pip
pip install -r requirements.txt

---
## Run

Place your Excel file in the repo root (default: `data_all.xlsx`) and run:

```bash
python analysis.py
```


## 📜 Run(執行程式)
Place your Excel file in the repo root (default: `data_all.xlsx`) and run:

```bash
python analysis.py
```
