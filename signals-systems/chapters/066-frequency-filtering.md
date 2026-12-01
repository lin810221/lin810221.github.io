# 頻域濾波：每個頻率的增益與相位

穩定LTI系統改變已有成分，不憑空產生新頻率。

## 分頻計算與重新合成
在轉換與卷積定理適用時，$Y(\omega)=H(\omega)X(\omega)$。若輸入由幾個正弦組成，可逐個求增益與相位，再用線性性相加；對無限時間穩態正弦，輸出頻率維持原值。非線性削波會產生諧波，時變調變會搬移頻譜，兩者不能用單一固定頻率乘法模型涵蓋。
## 一階低通的算例
對時間常數$\tau>0$的一階系統，
$$
\tau y'(t)+y(t)=x(t),\qquad
H(j\omega)=\frac1{1+j\omega\tau},
$$
因此
$$
|H(j\omega)|=\frac1{\sqrt{1+(\omega\tau)^2}},\qquad
\arg H(j\omega)=-\arctan(\omega\tau).
$$
在$\omega=1/\tau$，增益為$1/\sqrt2$、相位落後$\pi/4$，功率比例為一半。若使用Hz，截止頻率是$1/(2\pi\tau)$，不能漏掉圓周比例。這個模型可代表適當理想條件下的RC電路，但只有時間常數不等於已證明所有實體寄生、負載與元件非線性都可忽略。
對某時刻才開啟的正弦，總輸出還包含自然暫態。以有限資料畫頻譜時，先去除足夠暫態或明確分析整段，再比較穩態公式。課程的FIR專題也採內部穩態區塊取DFT，與保留完整啟動和尾端的時域CSV分開呈現，避免邊界把結果誤導成通帶失真。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/50.svg" target="_blank" rel="noopener" aria-label="放大LTI濾波在頻域逐頻率相乘"><img src="assets/figures/50.svg" alt="輸入頻譜乘上系統響應後，輸出不同頻率有不同幅度與相位。" loading="lazy"></a><figcaption>這是LTI零狀態關係；非線性、時間變動或非零初始總響應不能直接套用。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「頻域濾波：每個頻率的增益與相位」：指出輸入和系統各自定義，零初始與穩定條件也要保留。再用本節條件回答：一階低通在截止頻率的幅度衰減是零嗎？</p></div>

**練習：**一階低通在截止頻率的幅度衰減是零嗎？

<details><summary>展開解析</summary>

不是；幅度為直流增益的$1/\sqrt2$，約負3.01dB，並有相位落後。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py frequency`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec16/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
