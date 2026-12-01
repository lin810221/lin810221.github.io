# Parseval：能量在兩個域中的一致帳目

相同能量、不同積分變數，縮放不可混用。

## 連續時間的能量恆等式
若$x$是平方可積訊號，其CTFT以平方可積延伸定義，則
$$
E=\int_{-\infty}^{\infty}|x(t)|^2\,dt
=\frac1{2\pi}\int_{-\infty}^{\infty}|X(\omega)|^2\,d\omega.
$$
例如$x=e^{-at}u(t)$，$a>0$，時域能量為$1/(2a)$；頻域積分是$\tfrac1{2\pi}\int(a^2+\omega^2)^{-1}d\omega$，得到相同結果。這裡$X$多帶一個時間單位，頻率積分再除去時間單位，才能與時域量綱相符。
## 離散時間與有限DFT
對平方可和序列，DTFT只需積一個完整週期：
$$
\sum_n|x[n]|^2=\frac1{2\pi}\int_{-\pi}^{\pi}|X(e^{j\Omega})|^2\,d\Omega.
$$
對本課正向不縮放的$N$點DFT，則是
$$
\sum_{n=0}^{N-1}|x[n]|^2=\frac1N\sum_{k=0}^{N-1}|X[k]|^2.
$$
例如$[1,1]$的DFT為$[2,0]$，兩邊都為2。這是程式的強力驗證：漏掉反變換比例或頻域能量的除數，結果會隨長度改變。DFT能量恆等仍然只是有限序列的精確代數；若要近似物理訊號的能量，需另乘取樣間隔，並交代記錄範圍。窗函數、量測增益與單邊頻譜重排也會改變計算方式，不可把任何「頻譜平方總和」都稱為相同能量。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/39.svg" target="_blank" rel="noopener" aria-label="放大Parseval把同一能量放在兩種座標核對"><img src="assets/figures/39.svg" alt="時域能量和依約定縮放後的頻域能量並列，單位與比例不可漏。" loading="lazy"></a><figcaption>有限DFT有精確代數恆等；數值CT積分還有截斷與步長誤差。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「Parseval：能量在兩個域中的一致帳目」：在DT的DFT情況確認要除記錄長度，在CT確認二π因子。再用本節條件回答：長度4序列能量是10，未縮放DFT的平方模總和應是多少？</p></div>

**練習：**長度4序列能量是10，未縮放DFT的平方模總和應是多少？

<details><summary>展開解析</summary>

40；需除以4才回到時域能量10。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py parseval`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/mit6_003f11_lec17/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
