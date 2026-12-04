# 平移、陡峭化與曲率

用多種形狀看見單一duration的盲點。

## 情境向量

五節點的利率變化可寫成向量，單位先統一。平行上移100基點是每點同幅上升；本課扭轉是短端降100、中段不變、長端升100，其他節點線性排列。這是原創壓力情境，不是未來最可能路徑。
## 形狀與曝險

陡峭化、平坦化可能由短端或長端不同方向造成，不能只用名稱猜損益。蝶式變化讓中段相對兩端移動，同總期間的bullet和barbell可能反應不同。先畫節點變化，再配部位KDV01，避免只記口訣。
## 統計因子和假設情境

歷史PCA可把曲線共同變動摘要成若干因子，但樣本、幣別、期限及尺度會影響結果，統計因子不自動等於可交易風險因子。歷史解釋變異高也不保證下一次壓力只沿該方向。
## 實作界線

本課用可直接核對的節點向量和精確現金重估，沒有估計真實PCA、利率機率或最適交易。報告至少比較平移和非平行，再列信用、融資及選擇權等未在固定現金曲線模型中處理的風險；避免用很多情境列數假裝已涵蓋所有未知。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener" aria-label="放大同總風險，不同曲線形狀"><img src="assets/figures/21.svg" alt="同總風險，不同曲線形狀。基點方向為明示假設，沒有統計機率。" loading="lazy"></a><figcaption>基點方向為明示假設，沒有統計機率。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「同總風險，不同曲線形狀」：說明為何不能用平均變動代替整個向量。再回答本單元問題：總DV01配對後，短降長升的情境仍可能損失嗎？</p></div>

**練習：**總DV01配對後，短降長升的情境仍可能損失嗎？

<details><summary>展開解析</summary>

可能。節點分布、凸性、基差與現金變化未必相抵。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
