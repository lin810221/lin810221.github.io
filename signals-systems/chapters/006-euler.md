# Euler公式、正弦與相量表示

複指數把微分和線性系統的正弦響應整理成容易運算的形式。

## 從複指數取實部

$$
e^{j\theta}=\cos\theta+j\sin\theta,\qquad
\cos\theta=\frac{e^{j\theta}+e^{-j\theta}}2.
$$

$\theta$以弧度計，複指數模長一。實訊號$A\cos(\omega t+\phi)$可由$Ae^{j\phi}e^{j\omega t}$取實部；$Ae^{j\phi}$是固定頻率下的複振幅。兩個相同頻率正弦相加，可先加複振幅，再取實部，不能直接加相位或模長。

## 相同頻率和不同頻率要分開

兩個幅度一、相位相差π的餘弦相加為零；相差π／2則得到幅度$\sqrt2$且相位改變。不同頻率相加，通常不能用一個固定相量概括整條波形，需保留各頻率分量。不同教材使用峰值或RMS相量，幅度比例應先核對。

在LTI與適當存在條件下，複指數是系統特徵函數，輸出只乘上一個對應的複數增益；這是後面頻率響應的由來，不是對所有非線性和時間變動系統都成立。學習時先用單一頻率驗證，再把結果擴到可收斂的疊加。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/05.svg" target="_blank" rel="noopener" aria-label="放大旋轉相量的實部形成餘弦"><img src="assets/figures/05.svg" alt="複指數在單位圓上旋轉，實部隨時間形成正弦型曲線。" loading="lazy"></a><figcaption>以複數簡化線性系統運算，實際輸出需回到指定的實部或物理量。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「Euler公式、正弦與相量表示」：指出複數表示不是多了一個可直接量到的物理通道。再用本節條件回答：兩個相同頻率、幅度一且反相的訊號，總幅度是不是二？</p></div>

**練習：**兩個相同頻率、幅度一且反相的訊號，總幅度是不是二？

<details><summary>展開解析</summary>

不是。複振幅相加為零，總訊號完全抵消。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
