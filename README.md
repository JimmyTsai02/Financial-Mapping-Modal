# 智慧交易分類模型

> 基於機器學習的模型訓練，解決個人理財中的手動記帳痛點，透過 NLP 技術自動將銀行交易敘述轉換為標準化消費類別。

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-orange.svg)](https://scikit-learn.org/)

---

## 🎯 Problem & Solution

###  Pain Point
現代人的數位交易頻繁，信用卡帳單上充滿了像是 `PAYPAL *STEAM GAMES` 或 `UBER TRIP HELP.UBER` 等雜亂的敘述。使用者每月平均花費 **1-2 小時** 手動整理這些數據，效率極低且容易出錯。



---


## 📊 模型績效 (Model Performance)

使用真實個人交易數據集（Personal Finance Dataset）進行訓練與評估：

| Metric | Score | 說明 |
| :--- | :--- | :--- |
| **Accuracy** | **95.03%** | 在測試集上的整體準確率 |
| **Inference Time** | **< 10ms** | 單筆交易預測所需時間 |
| **Model Size** | **< 5MB** | 輕量化模型，易於部署至邊緣裝置 |

*(註：主要誤判發生在類似 Walmart 等複合式賣場，這屬於資料標註顆粒度問題，已列入後續優化項目。)*




### 專案結構
```text
smart-finance-api
├── train.py            # 模型訓練與評估管線 (Training Pipeline)
├── transactions.csv    # 原始數據 (Raw Data)
├── finance_classifier.joblib  # 訓練完成的模型 (The Brain)
└── requirements.txt    # 專案依賴套件
