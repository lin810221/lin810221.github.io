# Dirac脈衝、篩選性質與尺度

連續脈衝不是某個很高但有限的普通函數，箭頭標的是權重。

## 用作用於函數的積分理解

對足夠適當的測試函數：

$$
\int_{-\infty}^{\infty}x(t)\delta(t-t_0)dt=x(t_0),\qquad
\delta(at)=\frac1{|a|}\delta(t),\quad a\ne0.
$$

脈衝的面積權重和時間尺度有關；若$x$有跳躍、積分邊界恰在脈衝上或考慮分布乘法，需另說條件。不能把$\delta(0)$當成某個可直接乘除的數字，也不能任意將兩個Dirac相乘。

## 與階躍和窄脈衝的關係

在分布意義下$du/dt=\delta$。固定面積的窄矩形在適當極限可逼近脈衝，但每一個有限寬矩形仍有自己的頻寬與高度；數值模擬必須保留面積，寬度縮小時高度要相應增加。若只用一個值為一的CT網格點，面積會隨步長變小而趨零。

DT單位脈衝則是在一個整數位置等於一的普通序列，兩者不能混用。之後以脈衝表示取樣與傅立葉純音時，都會明列權重和轉換比例，不把有限FFT峰形當成理想脈衝。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/07.svg" target="_blank" rel="noopener" aria-label="放大連續階躍與Dirac脈衝的不同意義"><img src="assets/figures/07.svg" alt="階躍是函數，脈衝以箭頭和面積一標示，不把箭高視為有限幅度。" loading="lazy"></a><figcaption>脈衝以廣義函數理解；t等於零的階躍約定不改變一般積分。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「Dirac脈衝、篩選性質與尺度」：用積分說明脈衝面積，區分CT的Dirac與DT的Kronecker。再用本節條件回答：用步長$\Delta t$的一個值為一的網格點，就代表面積一的CT脈衝嗎？</p></div>

**練習：**用步長$\Delta t$的一個值為一的網格點，就代表面積一的CT脈衝嗎？

<details><summary>展開解析</summary>

不是。其面積尺度是$\Delta t$；若用窄矩形近似面積一脈衝，高度需按寬度倒數調整。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
