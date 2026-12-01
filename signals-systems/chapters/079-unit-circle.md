# 單位圓、DTFT與頻率響應的存在

在圓上代入的有理值，需要原序列的收斂支持。

## 沿單位圓評估
若Z轉換ROC包含單位圓，可令
$$
z=e^{j\Omega},\qquad H(e^{j\Omega})=H(z)\big|_{z=e^{j\Omega}}.
$$
這時得到DTFT，頻率對$\Omega$呈$2\pi$週期。對普通離散LTI脈衝響應，絕對可和保證這個條件，也保證BIBO穩定。
## 極點距離與增益
對$h[n]=(1-a)a^nu[n]$、$0<a<1$，
$$
H(e^{j\Omega})=\frac{1-a}{1-ae^{-j\Omega}},\qquad
|H|=\frac{1-a}{|e^{j\Omega}-a|}.
$$
單位圓上的點越靠近極點$a$，分母越小。此例在直流最近，形成低通；把極點移向負實軸，最近位置會移到高頻附近。極點圖能幫助理解形狀，但增益仍受零點與整體常數影響，不能只按一個距離推斷任意系統的完整曲線。
例如$a=0.8$，直流增益1，Nyquist增益$0.2/1.8=1/9$。若改成右側$a=1.2$，雖然分式在多數單位圓點有有限值，ROC卻不含單位圓，那些值不能冒充原增長脈衝響應的穩態DTFT。程式的頻率響應函式只評估代數有理式，呼叫端必須另外確認系統支撐和穩定條件；工具分工不能成為省略假設的理由。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/60.svg" target="_blank" rel="noopener" aria-label="放大DTFT是Z轉換在單位圓上的值"><img src="assets/figures/60.svg" alt="單位圓沿角度掃描，只有在ROC含它時才有相應通常DTFT。" loading="lazy"></a><figcaption>條件不滿足時，形式代入得到的分式不代表原序列的通常DTFT。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「單位圓、DTFT與頻率響應的存在」：分辨掃描角度Ω與極點半徑，單位圓外不能直接代成穩定頻響。再用本節條件回答：代數分母在某個頻率不為零，就能保證整個系統有DTFT嗎？</p></div>

**練習：**代數分母在某個頻率不為零，就能保證整個系統有DTFT嗎？

<details><summary>展開解析</summary>

不能；還要確認原序列收斂，常用充分條件是絕對可和，或Z轉換ROC包含單位圓。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py frequency`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec05/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
