# 投資組合保護與動態保險

真正的權利與交易規則，是不同形式的保護。

## 先理解這個問題

直接買賣權取得契約到期地板；動態保險則依規則調整風險資產，沒有相同的無條件契約付款。當價格跳躍、停牌或無法成交時，動態規則可能來不及降風險。比較兩者要同看成本、地板定義、資金與執行依賴。

## 定義、單位與條件

$$
\mathrm{Cushion}_t=\max(W_t-F_t,0),\qquad A_t=m\,\mathrm{Cushion}_t
$$

$W_t$ 是組合價值，$F_t$ 是指定保護基準，$m>0$ 為CPPI乘數，$A_t$ 為理論風險資產額。此簡式尚需槓桿上限與交易規則，不保證跳躍後仍守地板。

## 手算與情境判讀

若資產100、地板90、乘數3，風險資產30；若風險資產瞬間跌40%，損12，組合成88，已低於90。事後降倉不能補回跳躍當下的缺口。

## 使用邊界與檢查

本課介紹動態保護的機制與反例，未提供可執行CPPI產品或完整回測。保護性賣權也有權利金、到期錯配與對手風險，不能用「保險」名稱省略條件。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/53.svg" target="_blank" rel="noopener"><img src="assets/figures/53.svg" alt="動態保險的跳躍反例；CPPI乘數3，風險資產30跌40%，未能調倉前組合先到88。" loading="lazy"></a><figcaption>CPPI乘數3，風險資產30跌40%，未能調倉前組合先到88。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「動態保險的跳躍反例」：說明為何規則地板不是付款承諾。 再回答本單元問題：CPPI寫了地板90，為何仍可能跌到88？</p></div>

**練習：**CPPI寫了地板90，為何仍可能跌到88？

<details><summary>展開解析</summary>

地板是調倉規則的參考，不是對手承諾付款；大幅跳躍可能在能重新調倉前就穿越地板。

</details>

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
