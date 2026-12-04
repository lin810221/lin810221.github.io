# 內插、外推與曲線模型

節點之間怎麼連線，本身也是估值假設。

## logDF內插

已知節點 $a<b$及正因子，$a\leq t\leq b$，權重 $w=(t-a)/(b-a)$，本課採：

$$\ln D(t)=(1-w)\ln D(a)+w\ln D(b).$$

例如一年因子0.98、兩年0.94，1.5年為兩者幾何平均，約0.959792。不是零息率的簡單平均；選不同內插，非節點付款及風險分布也可能不同。
## 從時間零開始

本課加入時間零因子1，至第一節點用相同logDF規則，因此短段連續遠期為常數。節點以連續零息率儲存，內插的是對數因子，兩件事要區分。這能確保因子正，並不自動證明所有市場套利及可交易限制已處理。
## 外推需另外理由

曲線最大五年卻要估十年現金時，不能無聲延伸最後率。本課直接拒絕超出節點區間；若改用參數曲線或其他外推，必須明示長端形狀、資料及敏感度，不能將沒有觀察的地方當已知。
## 平滑曲線的定位

官方曲線可能採Svensson等估計，節點、擬合和樣本均有設計選擇。本課介紹目的而未實作完整參數校準、誤差加權或優化器。可重建教學節點不等於複製央行曲線方法，更不代表估計曲線每個點都可成交。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/12.svg" target="_blank" rel="noopener" aria-label="放大節點之間：logDF內插"><img src="assets/figures/12.svg" alt="節點之間：logDF內插。幾何連接正因子；零息率儲存與對數因子內插是不同操作。" loading="lazy"></a><figcaption>幾何連接正因子；零息率儲存與對數因子內插是不同操作。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「節點之間：logDF內插」：找出1.5年約0.959792，並說明外推限制。再回答本單元問題：一年0.98、兩年0.94，logDF內插1.5年因子約多少？</p></div>

**練習：**一年0.98、兩年0.94，logDF內插1.5年因子約多少？

<details><summary>展開解析</summary>

約0.959792，是幾何平均；本課不對五年外現金無聲外推。

</details>

## 來源與使用邊界

[ECB：Yield Curve Methodology](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_area_yield_curves/shared/pdf/technical_notes.pdf)。官方曲線方法；本課只實作明示逐步求解和logDF內插，沒有宣稱已估完整Svensson。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
