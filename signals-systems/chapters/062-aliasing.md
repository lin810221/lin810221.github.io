# 混疊、負頻率與Nyquist的邊界反例

樣本相同時，事後演算法沒有足夠資訊判斷原頻率。

## 頻率等價類
取樣率$f_s$下，複指數在頻率$f$與$f+kf_s$的樣本完全相同。常選有號代表頻率
$$
f_a=\left((f+f_s/2)\bmod f_s\right)-f_s/2,
\qquad -f_s/2\le f_a<f_s/2.
$$
例如$f_s=1000$Hz、$f=700$Hz，有號代表為負300Hz。對零相位餘弦，負300Hz又與正300Hz同值；但對帶相位或複指數，負號會牽涉相位及旋轉方向，不能一律取絕對值後宣稱所有資訊相同。
## 完全相同的樣本與消失的訊號
對整數$n$有
$$
\cos(2\pi700n/1000)=\cos(2\pi(-300)n/1000),\qquad
\sin(\pi n)=0.
$$
第二式說明取樣率正好為正弦頻率兩倍時，某些相位的連續訊號會留下全零樣本。若沒有帶限或其他先驗限制，同一組樣本可對應多種連續訊號，事後低通只能選其中一種解，不能證明它就是原訊號。
SignalBench在64個樣本比較700Hz與負300Hz餘弦，差異僅有浮點餘數，這是解析恆等式的數值示範，不是量測儀器精度報告。抗混疊需在不可逆的取樣或降採樣之前處理；數位降採樣前仍可先用數位低通，但已在ADC端折回來的干擾不能只靠知道取樣率消除。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/47.svg" target="_blank" rel="noopener" aria-label="放大700Hz與負300Hz在1000Hz取樣下樣本相同"><img src="assets/figures/47.svg" alt="兩個不同連續餘弦在相同取樣點重合，使用相同相位與振幅。" loading="lazy"></a><figcaption>資料由解析合成；樣本誤差只在浮點捨入尺度，不是實體ADC量測。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「混疊、負頻率與Nyquist的邊界反例」：說明僅從樣本無法知道原本是哪個連續頻率。再用本節條件回答：已經取到全零樣本，能判斷原訊號一定為零嗎？</p></div>

**練習：**已經取到全零樣本，能判斷原訊號一定為零嗎？

<details><summary>展開解析</summary>

不能；例如位於Nyquist頻率且相位落在零交越的非零正弦也會如此。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py aliasing`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec21/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
