# 組合風險的加總與標準化

先加金額曝險，再除相容組合價值。

## 金額風險線性加總

第 $j$項持有有符號數量 $q_j$，每單位DV01為 $d_j$，組合風險為：

$$DV01_P=\sum_jq_jd_j.$$

兩項長倉100及200金額風險，短倉150，淨150。不能先把正負部位取絕對值再聲稱已相抵，也不可把每100面額與每口數字直接相加。
## 加權期間

正價值長倉且同風險定義時，市場價值 $V_j$及期間 $D_j$可給：

$$D_P=\frac{\sum_jV_jD_j}{\sum_jV_j}.$$

各半市值期間2與8，組合期間5。若淨值接近零或有槓桿、短倉，這個標準化值可能極大或失去一般直觀，應同步呈現金額及總曝險。
## 不能平均的東西

組合YTM一般不是單張YTM的簡單平均，因多期現金需整體求率；信用評級字母也不能直接當連續數值平均來證明風險。基金公布的期間需查採哪種方法及資料日。
## 檢查流程

核對部位、幣別、價格、倍率和節點一致，先加每個節點曝險，再看淨DV01與壓力。不同信用或選擇權的工具即使DV01相等，也不代表經濟可互換。報告保存總長短部位、淨額及資金，避免以單一期間掩蓋槓桿。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener" aria-label="放大同總風險，不同曲線形狀"><img src="assets/figures/21.svg" alt="同總風險，不同曲線形狀。基點方向為明示假設，沒有統計機率。" loading="lazy"></a><figcaption>基點方向為明示假設，沒有統計機率。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「同總風險，不同曲線形狀」：說明為何不能用平均變動代替整個向量。再回答本單元問題：等市值長倉期間2與8，期間為何？</p></div>

**練習：**等市值長倉期間2與8，期間為何？

<details><summary>展開解析</summary>

5，前提是同定義同幣別；仍需檢查節點及信用分布。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
