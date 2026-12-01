# Z轉換的移位、卷積與ROC邊界

樣本索引的正負方向，會直接改變延遲因子。

## 雙側移位與指數乘法
在對應ROC內，雙側Z轉換性質為
$$
x[n-d]\longleftrightarrow z^{-d}X(z),\qquad
a^nx[n]\longleftrightarrow X(z/a),\quad a\ne0.
$$
正的$d$代表向右延遲，乘$z^{-d}$；提前則乘正次方。有限移位不改變有限非零極點決定的開環域，但可能影響0或無窮遠是否被納入。這些端點須依原式與支撐另外檢查。
## 卷積與共同環域
在可交換求和且有共同絕對收斂區域時，
$$
\mathcal Z\{x*h\}=X(z)H(z).
$$
結果ROC至少包含共同收斂區域，零極點相消可能擴大它。例如$h_1[n]=a^nu[n]$和$h_2[n]=\delta[n]-a\delta[n-1]$卷積後為$\delta[n]$。前者需要$|z|>|a|$，但最後結果是常數1，可在更大區域定義。只把ROC交集原封不動當最終答案，就會漏掉這件事。
另一方面，雙側移位式不直接處理「從0才開始計算」的遞迴初值。單側Z轉換對延遲會產生額外歷史樣本項，下一章會明列$y[-1]$。分析一段有限記錄的DFT時則又是循環位移模型，不是任意雙側延遲；三種情境的索引外觀相似，邊界條件卻不同。每次換工具都應先寫出求和範圍，而不是只記一個延遲符號。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/58.svg" target="_blank" rel="noopener" aria-label="放大Z轉換的ROC以半徑條件描述"><img src="assets/figures/58.svg" alt="右側幾何序列在極點半徑外收斂，單位圓另外標記。" loading="lazy"></a><figcaption>右側幾何比0.6的ROC在半徑0.6外；有限端點與零、無限遠需依序列判斷。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「Z轉換的移位、卷積與ROC邊界」：判定單位圓是否在ROC，不能把角度和半徑混為一談。再用本節條件回答：雙側延遲2樣本乘什麼因子，能直接代替單側初值公式嗎？</p></div>

**練習：**雙側延遲2樣本乘什麼因子，能直接代替單側初值公式嗎？

<details><summary>展開解析</summary>

乘$z^{-2}$；不能直接代替單側初值公式，後者還需要負索引的歷史項。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec05/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
