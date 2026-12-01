# Fick擴散、有限源與固定表面源

不同邊界給不同濃度剖面，不可只記一條曲線。

## 擴散方程與條件

$$
\frac{\partial C}{\partial t}=D\frac{\partial^2C}{\partial x^2}.
$$

此處假設一維、常數有效$D$、無額外漂移和反應。固定表面濃度與固定總劑量是不同邊界；界面偏析、濃度依賴和缺陷輔助擴散都可能讓簡式失效。

## 半無限有限源解

$$
C(x,t)=\frac{Q_d}{\sqrt{\pi Dt}}e^{-x^2/(4Dt)},\qquad
\int_0^\infty C\,dx=Q_d.
$$

$Q_d$是面劑量，$Dt$是平方長度。熱預算變四倍，分布長度變兩倍，表面濃度變一半，面積仍守恆。固定表面源則可用互補誤差函數解，總劑量隨時間增加，不能要求同樣面積守恆。

例：$Q_d=10^{17}\,\mathrm{m^{-2}}$、$Dt=10^{-15}\,\mathrm{m^2}$時表面濃度約$1.78\times10^{24}\,\mathrm{m^{-3}}$。這是教學解析模型，沒有宣稱該濃度已全部活化或符合低濃度近似。

## 固定表面源的另一個解

$$
C(x,t)=C_s\operatorname{erfc}\!\left(\frac{x}{2\sqrt{Dt}}\right),\qquad Q_d(t)=2C_s\sqrt{Dt/\pi}.
$$

這裡初始體區近似沒有此雜質，表面維持$C_s$、半無限且$D$固定。增加時間時總劑量會增加，與有限源守恆不同；同時把固定表面濃度和固定總劑量強加到同一簡解，會造成邊界矛盾。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener" aria-label="放大有限源擴散：劑量守恆、表面濃度下降"><img src="assets/figures/32.svg" alt="相同總劑量隨熱預算增加而展寬，表面濃度下降，兩曲線面積相同。" loading="lazy"></a><figcaption>半無限一維、固定總劑量、常數有效擴散；未含界面偏析、濃度依賴與TED。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「Fick擴散、有限源與固定表面源」：先看總積分再看峰值，解釋為何退火可同時活化又模糊接面。再檢查：擴散後峰值下降，是否必然代表雜質劑量流失？</p></div>

**練習：**擴散後峰值下降，是否必然代表雜質劑量流失？

<details><summary>展開解析</summary>

不必。有限源擴散可只將相同總量攤得更寬；需看積分而非只有峰值。

</details>

## 選讀：可重算的模型

完整解壓程式包，在 `examples` 執行 `python run_models.py diffusion`。這是明列條件的解析估計或合成資料；不是設備recipe、實際晶圓量測或製程TCAD。核心讀圖與練習不需程式。

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
