# 精確ZOH與Euler：離散化會改變極點

離散模型的穩定性，不能只從連續模型繼承。

## 分段常數輸入的精確取樣
對$\tau y'+y=x$、$\tau>0$，若$x[k]$在$[k\Delta t,(k+1)\Delta t)$保持常數，精確狀態遞迴為
$$
y[k+1]=a y[k]+(1-a)x[k],\qquad a=e^{-\Delta t/\tau}.
$$
輸入第$k$點作用在下一個取樣狀態，不是同時改寫$y[k]$。給$N$個區間輸入，會得到含初始狀態的$N+1$個狀態。本課`rc_zoh`依此回傳，避免常見的一格時間錯位。
## 前向Euler的步長限制
用導數近似得到
$$
y[k+1]=\left(1-\frac{\Delta t}{\tau}\right)y[k]+\frac{\Delta t}{\tau}x[k].
$$
其自然極點為$1-\Delta t/\tau$，要漸近穩定需$0<\Delta t/\tau<2$。精確ZOH極點則對所有正步長都在0與1之間。若步長比為1.5，Euler極點負0.5，雖然穩定卻會交替，原連續一階衰減並無這種形狀；若為2.5，Euler極點負1.5，直接發散。
精確ZOH只在所述分段常數輸入與理想一階模型下精確，不表示任意連續輸入都可無誤差替代。採樣輸入本身、未建模動態和浮點仍有各自誤差。驗證單位階躍時，狀態應吻合$1-e^{-k\Delta t/\tau}$，包括$k=0$；不要只從第一個更新後樣本開始畫而把初始狀態遺漏。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/68.svg" target="_blank" rel="noopener" aria-label="放大ZOH精確取樣與Euler近似不是同一離散化"><img src="assets/figures/68.svg" alt="相同CT時間常數，不同取樣週期下Euler極點可能跑到不穩定範圍。" loading="lazy"></a><figcaption>原CT一階穩定，不代表任意步長Euler數值模型也穩定。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「精確ZOH與Euler：離散化會改變極點」：比較精確指數極點和一步近似，說明近似有步長限制。再用本節條件回答：步長為時間常數的2.5倍，精確ZOH和Euler極點各是多少？</p></div>

**練習：**步長為時間常數的2.5倍，精確ZOH和Euler極點各是多少？

<details><summary>展開解析</summary>

分別為$e^{-2.5}$約0.082085與負1.5；Euler不穩定。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py zoh`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec06/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
