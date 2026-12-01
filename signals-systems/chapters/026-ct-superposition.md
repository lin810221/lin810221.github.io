# 連續疊加與卷積積分的由來

從小區間的權重走到積分，可以看出時間步長為何不能省。

## 脈衝表示與LTI

在適當分布與積分條件下：

$$
x(t)=\int_{-\infty}^{\infty}x(\tau)\delta(t-\tau)d\tau,
\qquad y(t)=\int_{-\infty}^{\infty}x(\tau)h(t-\tau)d\tau.
$$

$\tau$是積分中的位置，$t$是你正在求的輸出時間。$h(t-\tau)$不是把兩個波形在同一時刻直接點乘，而是每個位置的輸入都產生一個延遲響應，再加總。CT積分還帶時間單位，與DT和式不同。

## 用窄區間理解權重

若把輸入分成寬$\Delta\tau$的小區間，每個片段面積尺度為$x(\tau_k)\Delta\tau$，相應響應約為該權重乘$h(t-\tau_k)$。加總再取合適極限形成積分。若在數值中漏掉$\Delta\tau$，步長越小反而可能讓結果越大，顯示比例已錯。

若系統有直接通過項，脈衝響應可含Dirac，需以相應廣義運算保留輸入本身，不適合把它當一條普通有限曲線硬積分。後面RC例子沒有直接通過，便可用普通衰減函數示範；兩種情況在模型上要分開。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener" aria-label="放大連續疊加以窄區間逼近積分"><img src="assets/figures/20.svg" alt="許多平移響應依輸入與區間寬加權，極限形成卷積積分。" loading="lazy"></a><figcaption>離散數值估CT積分需乘時間步長；普通DT卷積不自動有這個因子。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「連續疊加與卷積積分的由來」：指出區間寬不能漏掉，分清CT和DT權重單位。再用本節條件回答：以普通DT卷積處理CT取樣波形後，為何常需再乘時間步長？</p></div>

**練習：**以普通DT卷積處理CT取樣波形後，為何常需再乘時間步長？

<details><summary>展開解析</summary>

因為正在近似CT積分，每個小區間權重包含時間寬度；普通DT和式本身沒有秒的比例。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec08/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
