# CD-SEM、TEM、AFM與代表性

影像不是沒有觀察條件的真值，工具也會影響樣本。

## 各工具看不同面向

CD-SEM常讀表面或相應可見邊緣；TEM剖面提供局部結構與材料資訊；AFM量表面高度但受探針形狀和接近能力限制。不同方法的「邊」與「厚」定義不必相同。

電子束可能造成充電或光阻收縮，樣本製備也可能帶來損傷。AFM探針無法進入很窄孔時，不能把量到的輪廓直接當孔底真形；TEM單點也可能漏掉晶圓分布。

## 量測預算要涵蓋抽樣

$$
\sigma_{observed}^2\approx\sigma_{process}^2+\sigma_{measurement}^2.
$$

此式需要相應獨立與加性假設；有工具偏差、相關或樣本交互作用時要更完整模型。若兩者標準差各0.5nm，觀察標準差約0.707nm，不是1nm。

尺寸驗收應列位置、邊緣演算法、取樣、量測狀態和不確定量。剖面切到一個漂亮位置，不能稱為全片填充或良率證明；反之局部異常也需確認其代表範圍。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/47.svg" target="_blank" rel="noopener" aria-label="放大厚度與CD量測有模型與抽樣"><img src="assets/figures/47.svg" alt="光學量測由反射訊號反推材料堆疊，電子顯微量測受輪廓與互動影響；抽樣位置同樣重要。" loading="lazy"></a><figcaption>取樣不足可能漏掉邊緣或局部異常；非破壞量測也有模型相依。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「CD-SEM、TEM、AFM與代表性」：指出待估參數與已知假設，說明多種堆疊可能得到相近訊號。再檢查：一張TEM看到沒有void，能否證明整片沒有void？</p></div>

**練習：**一張TEM看到沒有void，能否證明整片沒有void？

<details><summary>展開解析</summary>

不能。它提供局部證據，還需代表性抽樣、檢測和電性驗證。

</details>

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
