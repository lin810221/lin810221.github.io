# Cp、Cpk、Pp與Ppk的適用條件

能力指標是有假設的摘要，不是看到數字漂亮就能放行。

## 散布和置中分開

$$
C_p=\frac{USL-LSL}{6\sigma_{within}},\qquad
C_{pk}=\min\left(\frac{USL-\mu}{3\sigma_{within}},\frac{\mu-LSL}{3\sigma_{within}}\right).
$$

$USL,LSL$為上下規格，$\sigma_{within}$是合適子組內變動估計。用整體標準差的類似指標常稱Pp與Ppk；命名和實務定義需確認，不能把一組任意混合數據的樣本標準差直接冒充已驗證製程能力。

$$
P_p=\frac{USL-LSL}{6s_{overall}},\qquad P_{pk}=\frac{\min(USL-\bar x,\bar x-LSL)}{3s_{overall}}.
$$

此處$s_{overall}$是所報範圍的整體樣本標準差；長時間漂移或混合群體會影響它，因此需說明期間與分層，不能用命名差異掩蓋流程不穩定。

教學規格38至42nm、均值40nm、標準差0.5nm，置中時Cp與Cpk約1.33；均值移至41nm，Cp不變而Cpk約0.67。即使寬度不變，偏心已使一側裕量減少。

## 不先穩定，能力可能沒有持續意義

需要檢查時間穩定、量測系統、分布和分層。非正態尾端、有限樣本與混合族群下，固定六倍標準差的解讀可能不適用；數字也有估計不確定量。

選讀程式只回報明列資料的樣本散布描述，不宣稱它是已取得控制狀態的within估計。負Cpk也可以出現，表示均值已落到相應規格外，不能硬截成零掩蓋。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/49.svg" target="_blank" rel="noopener" aria-label="放大控制界限與規格界限的不同目的"><img src="assets/figures/49.svg" alt="時間序列繞製程中心變化，統計控制界限用於偵測變化，規格來自產品需求。" loading="lazy"></a><figcaption>人工序列；控制線與產品規格分開示意。資料可仍在規格內，卻已出現均值改變。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「Cp、Cpk、Pp與Ppk的適用條件」：找出穩定但偏離規格，以及在規格內但失控的兩種情況。再檢查：Cp高但Cpk低，最先看哪個面向？</p></div>

**練習：**Cp高但Cpk低，最先看哪個面向？

<details><summary>展開解析</summary>

先看均值是否偏心及規格方向，同時確認散布估計、穩定性和量測假設。

</details>

## 選讀：可重算的模型

完整解壓程式包，在 `examples` 執行 `python run_models.py capability`。這是明列條件的解析估計或合成資料；不是設備recipe、實際晶圓量測或製程TCAD。核心讀圖與練習不需程式。

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
