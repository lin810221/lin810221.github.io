# 幾何序列的頻譜與穩定響應

從可收斂的幾何和推導，不先背有理式。

## 收斂條件先於代數
對實數$a$，定義$x[n]=a^nu[n]$，其中$u[n]$在非負索引為1。若$|a|<1$，則
$$
X(e^{j\Omega})=\sum_{n=0}^{\infty}(ae^{-j\Omega})^n
=\frac1{1-ae^{-j\Omega}}.
$$
條件來自幾何級數的公比模長小於1。若$a=1.2$，相同有理式仍可在許多頻率代入，但原級數不收斂，因此不是該右側增長序列的普通DTFT。後面的Z轉換會把這個差異寫成收斂環域。
## 幅度、直流與算例
對實數$a$，分母平方模為$1+a^2-2a\cos\Omega$，所以
$$
|X(e^{j\Omega})|=\frac1{\sqrt{1+a^2-2a\cos\Omega}},\qquad X(1)=\frac1{1-a}.
$$
若把$h[n]=(1-a)a^nu[n]$作為因果低通脈衝響應，且$0<a<1$，其直流增益正好是1。取$a=0.5$，在$\Omega=0$的增益是1，在$\Omega=\pi$是$1/3$。這裡「低通」說明該特定參數下的形狀；當$a<0$時，高頻附近反而較強。接近單位圓的極點會造成更長的時間衰減，但有限長截斷頻譜與完整解析頻譜仍有尾部差異，應用幾何尾和估算，而不是宣稱數值剛好相同。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/41.svg" target="_blank" rel="noopener" aria-label="放大因果幾何序列的DTFT與極點距離"><img src="assets/figures/41.svg" alt="極點更靠近單位圓時，低頻響應更尖、時域衰減更慢。" loading="lazy"></a><figcaption>只對因果且模長小於一的幾何脈衝響應，單位圓在ROC內。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「幾何序列的頻譜與穩定響應」：核對已乘直流規一化係數，別把兩條峰高誤當不同增益定義。再用本節條件回答：把$a=0.5$改為0.9，脈衝響應尾巴會變長嗎？</p></div>

**練習：**把$a=0.5$改為0.9，脈衝響應尾巴會變長嗎？

<details><summary>展開解析</summary>

會；每一步保留的比例更高，衰減更慢。需使用$(1-a)$歸一化，才能同時保持直流增益為1。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py frequency`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec17/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
