# 交換估值、平價率與多曲線

預測現金與折現現金可以使用不同曲線。

## 先理解這個問題

對未來浮動付款，需要相容的預測遠期；對付款現值，需要與擔保及幣別相容的折現因子。只有在特定單曲線與重設假設下，才能把浮動腿簡化成因子差。既有交換固定率不變，市況改變後價值可以正也可以負。

## 定義、單位與條件

$$
V=N\sum_iD_i\alpha_i(K-F_i),\qquad K_{\mathrm{par}}=\frac{\sum_iD_i\alpha_iF_i}{\sum_iD_i\alpha_i}
$$

$D_i>0$ 是付款日折現因子，$F_i$ 是相容浮動預測率，$\alpha_i>0$ 為年分。公式採收固定方向，並假設所有未來浮動額可由給定遠期代表；已重設的期用實際固定值。

## 手算與情境判讀

名目100，兩期均一年，因子0.97、0.94，遠期3%、3.5%，固定4%，價值為1.44；平價率約3.2461%。這些因子與遠期是原創輸入，不是實際OIS校準。

## 使用邊界與檢查

本課函數接受明列因子、年分及遠期，未宣稱建立完整多曲線、擔保幣別切換或XVA引擎。無套利基準值也不包含所有交易成本與交易對手調整。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener"><img src="assets/figures/32.svg" alt="既有交換的遠期率敏感度；兩個年付款，折現0.97與0.94固定；不是完整曲線校準。" loading="lazy"></a><figcaption>兩個年付款，折現0.97與0.94固定；不是完整曲線校準。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「既有交換的遠期率敏感度」：固定率不動，觀察價值轉正或負。 再回答本單元問題：固定率等於加權平價率時，初始基準價值為何？</p></div>

**練習：**固定率等於加權平價率時，初始基準價值為何？

<details><summary>展開解析</summary>

在相同輸入與假設下為零；權重為折現因子乘年分，不是任意平均各期遠期。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py swap`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
