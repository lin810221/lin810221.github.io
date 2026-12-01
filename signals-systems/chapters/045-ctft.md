# CT傅立葉轉換的定義與反轉換

固定一套完整比例，是理解性質和比較軟體輸出的第一步。

## 本課使用角頻率約定

$$
X(\omega)=\int_{-\infty}^{\infty}x(t)e^{-j\omega t}dt,\qquad
x(t)=\frac1{2\pi}\int_{-\infty}^{\infty}X(\omega)e^{j\omega t}d\omega.
$$

$\omega$以每秒弧度計，前向無比例、反向除二π。若改用Hz為變數，指數和積分比例一起改，不能只把橫軸除二π卻保留所有原單位。不同約定都可合法，但一份推導必須前後一致。

## 積分的存在與重建條件

絕對可積是一個常用的充分條件，可保證通常前向轉換有良好性質；反轉換的點態等式還需相應條件或在適當意義下解讀。平方可積訊號可用能量框架，常數或純音則需廣義頻譜，不能一套普通積分包辦全部。

若$x$單位是伏，$X$通常帶伏秒，反向乘每秒角頻率積分再回到伏。有限記錄的DFT是另一個代數運算；要估CT積分，還要取樣步長、時間起點、截斷與頻率對應。把FFT數字直接貼上CTFT標籤，會同時漏掉定義和條件。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/34.svg" target="_blank" rel="noopener" aria-label="放大因果衰減指數的CT傅立葉轉換"><img src="assets/figures/34.svg" alt="實部偶、虛部奇的頻譜來自同一實值時域訊號。" loading="lazy"></a><figcaption>時域為每秒衰減率一的因果指數；轉換採前向無比例、反向除二π。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「CT傅立葉轉換的定義與反轉換」：讀出零頻值，再核對共軛對稱與正負頻率。再用本節條件回答：使用角頻率前向不縮放的約定，反向是否也可以不加比例？</p></div>

**練習：**使用角頻率前向不縮放的約定，反向是否也可以不加比例？

<details><summary>展開解析</summary>

不能。此約定的反向需要乘$1/(2\pi)$，否則整體幅度不正確。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec16/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
