# 實正弦級數、複數係數與對稱

不同教材的常數項約定不同，換形式前要先看定義。

## 本課的實形式

採常數項$a_0$直接表示平均，而不是$a_0/2$：

$$
x(t)=a_0+\sum_{k=1}^{\infty}[a_k\cos(k\omega_0t)+b_k\sin(k\omega_0t)].
$$

對實訊號，$a_0=c_0$、$a_k=2\operatorname{Re}c_k$、$b_k=-2\operatorname{Im}c_k$，且$c_{-k}=c_k^*$。若來源使用另一種常數符號，必須先轉換，不能以名稱相同就直接抄數值。

## 理想奇方波算例

取週期二π、正半週一、負半週負一的奇方波，只有正弦奇次諧波：

$$
b_k=\begin{cases}4/(\pi k),&k\text{為奇數},\\0,&k\text{為偶數}.
\end{cases}
$$

正$k$的複數係數為$-2j/(\pi k)$，不能把正弦係數$4/(\pi k)$直接叫成雙側模長。奇偶對稱可簡化積分，但要使用相同週期和原點；平移後的方波相位改變，係數未必仍純虛。

練習分別用一個正弦項和一對複指數重建相同波形，再比較常數與正負係數。這比背兩張不相容的係數表更容易保留比例。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener" aria-label="放大級數頻譜是離散諧波係數"><img src="assets/figures/32.svg" alt="實方波的正弦係數只在奇次非零，頻率位置來自共同基頻。" loading="lazy"></a><figcaption>本圖畫正弦級數係數，未將它冒稱雙側複數係數的模長。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「實正弦級數、複數係數與對稱」：區分係數的複數形式與正弦形式，避免多一倍幅度。再用本節條件回答：把方波正弦係數$4/\pi$當成正頻率複數係數模長，會多幾倍？</p></div>

**練習：**把方波正弦係數$4/\pi$當成正頻率複數係數模長，會多幾倍？

<details><summary>展開解析</summary>

會變成正確值的兩倍；相應雙側每一側模長是$2/\pi$。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
