# 雙側Z轉換：把離散模態放進複平面

Z轉換不只有一個分式，還有決定收斂的環域。

## 定義與幾何加權
對複變數$z=re^{j\Omega}$，定義
$$
X(z)=\sum_{n=-\infty}^{\infty}x[n]z^{-n}
=\sum_nx[n]r^{-n}e^{-j\Omega n}.
$$
半徑$r$控制指數加權，角度對應數位角頻率。收斂區域通常是以原點為中心的環域；不包含未消除的極點。單位圓$r=1$時，如果級數收斂，就回到DTFT。
## 右側幾何序列
對非零$a$，右側$x[n]=a^nu[n]$給出
$$
X(z)=\sum_{n=0}^{\infty}(az^{-1})^n
=\frac1{1-az^{-1}}=\frac z{z-a},\qquad |z|>|a|.
$$
例子$a=1/2$的ROC在半徑0.5之外，包含單位圓，所以有穩定頻譜；$a=2$的右側序列ROC在半徑2之外，不含單位圓。這個差別正好對應時間序列是否向正索引衰減。
在$z=0$或無窮遠處，應依原始序列與等價有理式極限檢查，而不是把每個$z^{-1}$都當成不可去極點。本課數值ROC小工具為避免特殊點的代數歧義，限制輸入$z\ne0$且$a\ne0$，並把開環域邊界排除；這是工具契約，不是宣稱Z轉換永遠不能在0討論。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/58.svg" target="_blank" rel="noopener" aria-label="放大Z轉換的ROC以半徑條件描述"><img src="assets/figures/58.svg" alt="右側幾何序列在極點半徑外收斂，單位圓另外標記。" loading="lazy"></a><figcaption>右側幾何比0.6的ROC在半徑0.6外；有限端點與零、無限遠需依序列判斷。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「雙側Z轉換：把離散模態放進複平面」：判定單位圓是否在ROC，不能把角度和半徑混為一談。再用本節條件回答：$2^nu[n]$能把$z$直接設在單位圓來當DTFT嗎？</p></div>

**練習：**$2^nu[n]$能把$z$直接設在單位圓來當DTFT嗎？

<details><summary>展開解析</summary>

不能；其ROC為$|z|>2$，單位圓不在收斂範圍內。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py roc`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec05/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
