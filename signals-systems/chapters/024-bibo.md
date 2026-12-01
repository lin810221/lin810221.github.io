# BIBO穩定與有界輸入反例

穩定需對所有有界輸入成立，衰減的一個測例不足以證明。

## 有界到有界

若每個有界允許輸入都產生有界輸出，稱BIBO穩定。對普通函數型CT脈衝響應和普通DT序列，LTI可用：

$$
\int_{-\infty}^{\infty}|h(t)|dt<\infty,\qquad
\sum_{n=-\infty}^{\infty}|h[n]|<\infty.
$$

例如右側$0.5^n$的絕對和有限，若作脈衝響應便穩定；右側單位階躍的絕對和無限，對單位階躍輸入累積成無界斜坡。單位圓上的不衰減模式需特別檢查，不能只看一小段模擬沒有爆掉。

## 正確理解判據範圍

純延遲CT含Dirac，不是普通絕對值積分的函數，應以有限測度等廣義框架理解；它把有界輸入平移後仍有界，因此穩定。不能因為程式不能對Dirac算一般積分就宣稱延遲器不穩定。

初始狀態的內部模式和零狀態BIBO也要分開。外部傳遞函數可能相消某些內部不穩定狀態，後面會討論。此處先學會用一個有界輸入造成無界輸出來否定，以及用適當判據證明，而不是以因果或極點符號口訣取代定義。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener" aria-label="放大因果與BIBO穩定檢查不同條件"><img src="assets/figures/18.svg" alt="因果檢查是否用未來，穩定檢查有界輸入是否總有有界輸出。" loading="lazy"></a><figcaption>LTI下可用脈衝支撐判因果、絕對可積／可和判BIBO；純延遲含Dirac需廣義處理。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「BIBO穩定與有界輸入反例」：為提前器和積分器各指出一個性質，避免把因果當成穩定。再用本節條件回答：因果積分器對單位階躍產生斜坡，這能否否定它的BIBO穩定？</p></div>

**練習：**因果積分器對單位階躍產生斜坡，這能否否定它的BIBO穩定？

<details><summary>展開解析</summary>

能。輸入有界而輸出無界，是合法反例；仍應說明採用的積分器和初始規則。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
