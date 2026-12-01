# 複指數傅立葉級數與係數

先固定週期和比例，才能談每個諧波到底有多少權重。

## 一對完整定義

令$x(t)$以$T_0>0$為週期、$\omega_0=2\pi/T_0$。在相應收斂意義下：

$$
x(t)=\sum_{k\in\mathbb Z}c_ke^{jk\omega_0t},\qquad
c_k=\frac1{T_0}\int_{t_1}^{t_1+T_0}x(t)e^{-jk\omega_0t}dt.
$$

可選任意完整一週期區間，不能任意換成較短窗口卻保留同一公式。$c_0$是時間平均，$c_k$和原訊號同幅度單位。投影時的負號和$1/T_0$來自正交規一化。

## 存在和重建的意義

平方可積於一週期的訊號可在平均平方意義下用級數處理；適當分段平滑條件下，連續點可點態收斂，跳躍點趨向左右極限平均。這些不是對所有任意函數、所有點都無條件相等的保證。

純餘弦$A\cos(\omega_0t+\phi)$在正負一諧波各有$c_1=Ae^{j\phi}/2$和$c_{-1}=Ae^{-j\phi}/2$，其餘零。每一側係數不是完整餘弦幅度，後面單側譜的兩倍關係就從這裡來。先用這個最小例子核對，能抓出大量頻譜倍率錯誤。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/31.svg" target="_blank" rel="noopener" aria-label="放大傅立葉級數以諧波重建週期波形"><img src="assets/figures/31.svg" alt="方波用不同數量奇次正弦疊加，跳躍附近仍有振鈴。" loading="lazy"></a><figcaption>理想跳躍附近的Gibbs超越不隨諧波數直接消失，寬度則縮小。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「複指數傅立葉級數與係數」：指出基頻、諧波和跳躍點，分清點態與能量意義。再用本節條件回答：幅度二的零相位餘弦，雙側複數級數在正一諧波的係數是二嗎？</p></div>

**練習：**幅度二的零相位餘弦，雙側複數級數在正一諧波的係數是二嗎？

<details><summary>展開解析</summary>

不是。正負一各為一，兩側相加才形成幅度二的實餘弦。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
