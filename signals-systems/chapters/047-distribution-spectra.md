# 常數、純音與脈衝的廣義頻譜

理想週期訊號不能假裝成一個普通可積的窄峰。

## 保留二π與權重

在本課角頻率約定和適當分布意義下：

$$
\delta(t-t_0)\longleftrightarrow e^{-j\omega t_0},\qquad
1\longleftrightarrow2\pi\delta(\omega).
$$

因此$e^{j\omega_0t}$對應$2\pi\delta(\omega-\omega_0)$。實餘弦有兩側：

$$
A\cos(\omega_0t+\phi)\longleftrightarrow
\pi A[e^{j\phi}\delta(\omega-\omega_0)+e^{-j\phi}\delta(\omega+\omega_0)].
$$

兩側權重為共軛，負頻不是另外一個獨立實體振盪器；它和正頻一起表示實波形。

## 有限記錄會得到另一種圖

將純音截成有限窗口，頻譜不再是理想Dirac，而是和窗口頻譜相關的形狀。FFT中的峰高依長度、窗、縮放和是否整數bin而變，不能把峰高當成Dirac的有限幅度。

持續純音有非零功率但非有限能量，不能把Dirac任意平方後套普通能量Parseval。需要區分能量譜與功率的框架；本課先用明列係數和長時間平均處理，避免以非法分布運算得到看似精確數字。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/36.svg" target="_blank" rel="noopener" aria-label="放大常數與純正弦的頻譜以脈衝線表示"><img src="assets/figures/36.svg" alt="零頻常數與正負頻率純音用箭頭標示權重，不畫成有限高度細峰。" loading="lazy"></a><figcaption>各箭頭代表形式頻譜的權重，未使用有限記錄FFT假扮理想Dirac。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「常數、純音與脈衝的廣義頻譜」：分辨Dirac權重與普通頻譜值，也不要把負頻當成另一顆實體振盪器。再用本節條件回答：FFT把有限純音畫出一個有限高峰，是否就是理想Dirac在該頻率的幅度？</p></div>

**練習：**FFT把有限純音畫出一個有限高峰，是否就是理想Dirac在該頻率的幅度？

<details><summary>展開解析</summary>

不是。Dirac以權重定義；有限記錄峰形和峰高受窗口、長度及縮放影響。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec16/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
