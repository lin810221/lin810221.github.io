# 衰減指數與矩形的轉換對

一個有理頻譜與一個sinc頻譜，能檢查大量比例與寬度直覺。

## 因果指數

對$a>0$，直接積分：

$$
e^{-at}u(t)\ \longleftrightarrow\ \frac1{a+j\omega}.
$$

實部偶、虛部奇，零頻值$1/a$等於時域面積。若時域再乘$a$，DC才為一；不要在未說明的情況把兩種圖互換。

## 中心矩形與本課sinc

$$
\operatorname{sinc}(v)=\frac{\sin(\pi v)}{\pi v},\quad\operatorname{sinc}(0)=1,
\qquad A\operatorname{rect}(t/T)\longleftrightarrow AT\operatorname{sinc}\!\left(\frac{\omega T}{2\pi}\right).
$$

$T>0$為完整寬度，第一個非零正頻零點是$2\pi/T$。寬度一秒、幅度一的矩形，零頻為一、首零點每秒二π弧度；若寬度加倍，首零點減半而零頻加倍。這不是把所有曲線各自峰值規一化後仍能看出的全部資訊。

不同來源將sinc定義成無π版本，公式會相應改寫。每次使用先核對定義、中心與延遲，再用零頻面積和零點位置驗算，避免只背形狀。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/35.svg" target="_blank" rel="noopener" aria-label="放大矩形脈衝與sinc頻譜的寬窄關係"><img src="assets/figures/35.svg" alt="較寬矩形有更窄主瓣與較高零頻值，不能任意把高度也規一化掉。" loading="lazy"></a><figcaption>中心矩形採幅度一，sinc在本課定義為sin(πx)除πx。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「衰減指數與矩形的轉換對」：由第一個頻譜零點反推寬度，同時追蹤面積。再用本節條件回答：中心矩形寬度加倍且高度固定，頻譜零頻值和首零點如何變？</p></div>

**練習：**中心矩形寬度加倍且高度固定，頻譜零頻值和首零點如何變？

<details><summary>展開解析</summary>

零頻面積加倍，首零點角頻率減半；不是單純整張圖等比例縮放。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec16/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
