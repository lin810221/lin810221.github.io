# DTFT：無限序列與連續的週期頻率軸

離散的是時間索引，頻率仍是一個連續變數。

## 定義與反變換
本課使用數位角頻率$\Omega$，單位為弧度每樣本，定義
$$
X(e^{j\Omega})=\sum_{n=-\infty}^{\infty}x[n]e^{-j\Omega n},\qquad
x[n]=\frac1{2\pi}\int_{-\pi}^{\pi}X(e^{j\Omega})e^{j\Omega n}d\Omega.
$$
絕對可和序列保證頻譜連續且級數良好收斂；平方可和時可以能量意義解讀。因為整數$n$滿足$e^{-j2\pi n}=1$，頻譜對$\Omega$具有$2\pi$週期。負頻率與接近$2\pi$的頻率是同一個圓上的不同表示，不是額外的獨立頻帶。
## 有限序列的連續頻譜
對$x[0]=1,x[1]=1$，其他索引為零，直接代入得到
$$
X(e^{j\Omega})=1+e^{-j\Omega}
=2e^{-j\Omega/2}\cos(\Omega/2).
$$
在$\Omega=0$得到2，在$\Omega=\pi$得到0。其相位在零點附近不能隨意連續延伸；幅度改變符號時還需考慮相位分支。這個頻譜在兩個樣本之間仍有無限多個頻率可評估，與只回傳有限格點的DFT不同。若給定取樣率$f_s$，才可使用$\Omega=2\pi f/f_s$轉成Hz；單看一個序列而沒有取樣時間，不能斷言峰值對應幾Hz。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大DTFT在每樣本二π後重複"><img src="assets/figures/40.svg" alt="有限離散序列的DTFT在不同週期呈相同連續頻率曲線。" loading="lazy"></a><figcaption>離散時間造成頻率週期性；並非連續時域訊號的頻譜自動週期。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「DTFT：無限序列與連續的週期頻率軸」：指出這裡是頻率連續、時域離散，和DFT格點不同。再用本節條件回答：兩點序列的DTFT能在$\Omega=0.3$評估嗎？</p></div>

**練習：**兩點序列的DTFT能在$\Omega=0.3$評估嗎？

<details><summary>展開解析</summary>

可以；DTFT頻率連續。DFT只是選定有限格點評估，不限制DTFT只能出現在那些位置。

</details>

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec17/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
