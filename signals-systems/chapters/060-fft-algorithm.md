# FFT是計算DFT的方法：複雜度與實作契約

演算法加速不改變轉換定義，也不修復混疊。

## 奇偶拆分的核心
對偶數$N$，把輸入拆成偶索引與奇索引兩半，其DFT分別為$E[k],O[k]$。令$W_N=e^{-j2\pi/N}$，則
$$
X[k]=E[k]+W_N^kO[k],\qquad
X[k+N/2]=E[k]-W_N^kO[k],\quad0\le k<N/2.
$$
重複拆分到單點，就得到radix-2結構。直接DFT需要量級為$N^2$的運算，radix-2 FFT為$N\log_2N$。兩者應回傳相同的數學對象，差別主要是運算次序與浮點累積誤差。
## 本課實作與驗證範圍
範例使用迭代蝶形與位元反轉，接受正整數二次方長度，最大16384點。這是教學實作的明確上限；一般FFT函式庫還有混合基數與其他長度演算法，不能誤說所有FFT只能處理二次方。正向不縮放，反向除以$N$，所以
$$
\operatorname{IFFT}(\operatorname{FFT}(x))\approx x.
$$
用小長度直接DFT作獨立基準，比只做往返檢查更有力，因為兩個方向若同時用了錯誤約定，往返仍可能過關。再加上已知純音格點、Parseval與線性卷積比對，能檢查比例、符號與邊界。補零、加窗、取單邊振幅都是FFT外部的分析決策；演算法本身不會知道取樣率，也不會把已混疊的高頻還原。效能比較應在相同輸入與相同輸出契約下進行。

## 圖解練習與解析

<figure class="sg-figure"><a href="assets/figures/43.svg" target="_blank" rel="noopener" aria-label="放大DFT把有限記錄映到有限頻率格點"><img src="assets/figures/43.svg" alt="整數bin純音的單側幅度落在指定格點，頻率軸由取樣率決定。" loading="lazy"></a><figcaption>單側幅度縮放與DC／Nyquist例外需明列；DFT不是CTFT。</figcaption></figure>

<div class="sg-task"><strong>讀圖任務</strong><p>「FFT是計算DFT的方法：複雜度與實作契約」：用取樣率除長度得到bin間距，但不要直接當作可分辨兩音的充分條件。再用本節條件回答：本課FFT拒絕長度6，代表長度6的DFT不存在嗎？</p></div>

**練習：**本課FFT拒絕長度6，代表長度6的DFT不存在嗎？

<details><summary>展開解析</summary>

不代表；DFT對任何正整數長度都有定義。限制來自此處選用的radix-2演算法。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py fft`。核心閱讀不需要程式；有限記錄、解析模型與實體量測各有不同驗證範圍。

## 來源與約定

[官方講義或方法](https://www.dspguide.com/)；當日查核2026-12-01，經典課程保留原年份，詳見[來源與驗證](#096-sources)。本課原創整理，非講義翻譯或圖像重製。單位、取樣率、轉換比例與支撐須依本節定義。
