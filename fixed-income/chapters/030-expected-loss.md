# 預期損失與風險中性機率

損失模型需要清楚的機率、期間及曝險。

## 單期預期損失

同一期間、簡化固定違約曝險 $EAD\geq0$、實體違約機率 $0\leq PD\leq1$及損失率 $0\leq LGD\leq1$：

$$EL=EAD\times PD\times LGD.$$

曝險100、違約2%、損失60%，期望損失1.2。這是期望金額，單次可能零損失或很大損失；不等於所有風險的資本準備或可保證上限。
## 回收與條件

損失率常和回收相關，但回收金額及時點可能隨景氣、擔保及順位改變。若曝險、機率與回收彼此相關，簡單三項平均相乘未必等於完整期望，需更細模型。多期也不能把每年PD直接相加而忽略存續。
## 定價機率不同

信用工具價格反映風險補償及流動性，從價格校準出的風險中性機率不自動等於未來實體違約頻率。把利差除損失率當成實際PD，需要非常強且通常不足的假設。
## 用途分開

投資定價、內部風險及會計減損有不同範圍與制度，不可因符號相似就通用。本課EL是原理算例，不是正式IFRS9、監理資本或評級模型；另章的風險中性零息模型也會明確標回收時點，避免混成實證預測。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/23.svg" target="_blank" rel="noopener" aria-label="放大利差不只有違約損失"><img src="assets/figures/23.svg" alt="利差不只有違約損失。200基點差額不能無條件轉成實際違約機率。" loading="lazy"></a><figcaption>200基點差額不能無條件轉成實際違約機率。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「利差不只有違約損失」：提出高利差的兩種替代解釋。再回答本單元問題：曝險100、PD2%、LGD60%，EL多少？</p></div>

**練習：**曝險100、PD2%、LGD60%，EL多少？

<details><summary>展開解析</summary>

1.2；是所定期間的期望損失，不是單次必然損失或風險上限。

</details>

## 來源與使用邊界

[CFA Institute：Credit Default Swaps](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/credit-default-swaps)。正式2026公開參考頁；只介紹契約及受限信用模型，不宣稱完整CDS報價引擎。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
