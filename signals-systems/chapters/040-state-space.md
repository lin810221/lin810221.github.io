# 狀態、初始能量與輸出映射

狀態讓系統記憶有明確身份，也說明外部傳遞函數可能看不見某些內部模式。

## 用有限維向量記憶過去

以$\mathbf q$為狀態、$u$為輸入，固定係數CT模型：

$$
\dot{\mathbf q}=A\mathbf q+Bu,\qquad y=C\mathbf q+Du.
$$

在相應有限維線性模型中，初值$\mathbf q(0)$和輸入共同決定未來。矩陣尺寸要相容，$D$表示可能的直接通過。狀態不必唯一，選不同座標可描述相同外部行為。

## 零輸入和受迫部分

$$
\mathbf q(t)=e^{At}\mathbf q(0)+\int_0^t e^{A(t-\tau)}Bu(\tau)d\tau.
$$

這是前面一階公式的矩陣版本。矩陣指數不是逐元素取指數；可透過冪級數、對角化或數值方法定義，退化或不可對角化情況不能硬套簡單特徵向量公式。

DT以下一狀態$\mathbf q[n+1]=A_d\mathbf q[n]+B_du[n]$描述，和「當下輸出已含當下輸入」的差分形式需對好索引。將狀態在更新前或後輸出，都可以是合法模型，但不能在程式和數學之間不知情地換掉。後面的ZOH實作會保留起始狀態，讓這個差異可檢查。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/28.svg" target="_blank" rel="noopener" aria-label="放大總響應分成零輸入與零狀態"><img src="assets/figures/28.svg" alt="一階微分系統的初始狀態衰減和受迫階躍響應相加。" loading="lazy"></a><figcaption>固定一秒時間常數；傳遞函數乘輸入通常描述零初始的零狀態部分。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「狀態、初始能量與輸出映射」：零輸入仍可有輸出，說明非零初始條件對總映射的影響。再用本節條件回答：矩陣指數$e^{At}$可以把$A$每個元素各自取指數嗎？</p></div>

**練習：**矩陣指數$e^{At}$可以把$A$每個元素各自取指數嗎？

<details><summary>展開解析</summary>

不可以。它是矩陣函數，須以相應定義或算法計算，且矩陣乘法結構重要。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
