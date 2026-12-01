# 左右側Z轉換：同一極點的不同時間方向

環域與支撐一起決定序列，負號仍然重要。

## 兩種幾何展開
對非零$a$，已知右側對應。左側以負索引求和，得到
$$
a^nu[n]\longleftrightarrow\frac1{1-az^{-1}},\quad |z|>|a|,
$$
$$
-a^nu[-n-1]\longleftrightarrow\frac1{1-az^{-1}},\quad |z|<|a|.
$$
左側在$n\le-1$存在，且帶負號。用$m=-n\ge1$換元，和式為$-\sum_{m=1}^{\infty}(z/a)^m$，恰好得到同一有理式。若把階躍寫成$u[-n]$，就會多包含原點樣本，轉換也不同。
## 穩定與因果可以分離
當$a=2$，右側序列向未來成長，不穩定；左側序列向負無窮衰減，ROC在半徑2內，包含單位圓，因而可以穩定但非因果。當$a=0.5$，情況反過來：右側穩定，左側不穩定。這與拉普拉斯的左右半平面故事完全平行，但幾何形狀從垂直帶變成圓環。
若有多個不同半徑的極點，可能出現右側、左側與雙側的多種ROC。它們必須是一個共同收斂的環域，而不是任意挑幾個互不相連區塊。從分式反推時域時，先畫出候選環域，再按每一項的支撐展開；只做部分分式而不說ROC，仍無法唯一回答序列。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/59.svg" target="_blank" rel="noopener" aria-label="放大同一Z有理式可代表不同方向的序列"><img src="assets/figures/59.svg" alt="右側與左側幾何序列使用不同ROC，左側包含特定負號和負索引。" loading="lazy"></a><figcaption>本例限制非零幾何比，避免把退化成有限序列的ROC細節混入。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「左右側Z轉換：同一極點的不同時間方向」：先列支撐，再使用幾何級數展開，不只查代數表。再用本節條件回答：$a=2$時，哪個支撐能讓ROC包含單位圓？</p></div>

**練習：**$a=2$時，哪個支撐能讓ROC包含單位圓？

<details><summary>展開解析</summary>

左側$-2^nu[-n-1]$，ROC為$|z|<2$；它穩定但非因果。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py roc`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec05/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
