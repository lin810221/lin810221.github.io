# 赫茲、角頻率與取樣率的換算

符號相似但單位不同，是訊號計算最常見的錯誤來源。

## 三種頻率分別保留單位

本課以$f$表示每秒週期數Hz，$\omega$表示連續角頻率每秒弧度，$\Omega$表示離散角頻率每樣本弧度：

$$
\omega=2\pi f,\qquad \Omega=\omega T_s=2\pi\frac f{f_s},\qquad f_s=\frac1{T_s}.
$$

例如10Hz正弦以100Hz取樣，連續角頻率$20\pi\,\mathrm{rad/s}$，離散角頻率$0.2\pi\,\mathrm{rad/sample}$。兩者都含弧度，卻不能直接把數字放在同一橫軸。若取樣率改成200Hz而物理頻率不變，離散角頻率就減半。

## 振幅、能量與轉換也有單位

若$x(t)$是伏，對時間積分會帶秒；CT傅立葉積分的頻譜通常帶伏秒。普通DT和式只對索引求和，不自動帶秒。數值CT積分需乘時間步長，不能把同一段樣本的DT卷積值直接當CT卷積值。

讀圖先看橫軸是時間、索引、Hz還是角頻率，再看縱軸是幅度、平方量、密度或轉換係數。幅度頻譜和功率譜也不能任意用同一dB倍率；這些定義會在使用處說明。把單位檢查放在推導前，比在最後補一個標籤更能抓出漏比例和錯取樣率。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/02.svg" target="_blank" rel="noopener" aria-label="放大赫茲、每秒弧度與每樣本弧度"><img src="assets/figures/02.svg" alt="同一頻率經取樣率換成不同單位，連續與離散角頻率分別標記。" loading="lazy"></a><figcaption>後文小寫ω用於連續時間，大寫Ω用於離散時間；不混用兩種橫軸。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「赫茲、角頻率與取樣率的換算」：把10Hz、取樣率100Hz換成每秒弧度和每樣本弧度。再用本節條件回答：100Hz取樣的10Hz訊號，其離散角頻率是$20\pi$每樣本弧度嗎？</p></div>

**練習：**100Hz取樣的10Hz訊號，其離散角頻率是$20\pi$每樣本弧度嗎？

<details><summary>展開解析</summary>

不是。$20\pi$是每秒弧度；乘取樣週期0.01秒後是$0.2\pi$每樣本弧度。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
