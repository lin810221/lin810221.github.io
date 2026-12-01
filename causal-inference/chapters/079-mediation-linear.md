# 線性乘積、交互作用與尺度

熟悉的係數乘積，是特定結構的結果，不是一般中介定理。

## 無交互作用的特例
設$M=\alpha_0+\alpha_AA+U_M$，$Y=\beta_0+\beta_AA+\beta_MM+U_Y$，並有足以作因果解讀的獨立外生誤差等條件。則直接效果$\beta_A$、間接效果$\alpha_A\beta_M$、總效果兩者相加。
取$\alpha_A=2,\beta_A=1,\beta_M=3$，得到1、6、7。只有兩次觀察回歸係數相似，並不能證明這些結構條件。
## 加上處置中介交互作用
若結果另含$\beta_{AM}AM$，且$\mathbb E[M(0)]=\alpha_0$，前節那組天然分解為
$$
\operatorname{NDE}=\beta_A+\beta_{AM}\alpha_0,\qquad
\operatorname{NIE}=(\beta_M+\beta_{AM})\alpha_A,
$$
而控制直接效果為$\beta_A+\beta_{AM}m$。基準中介、天然中介分布和交互作用都會改變結果，不能仍報同一個固定A係數。
二元、對數、存活或其他非線性尺度還有更多細節。把logistic係數相乘不自動得到風險差上的天然間接效果；需從定義和識別式重新計算。
本課可執行入口只實算無交互作用的明列線性SCM，互動另展示宣告交互作用下的解析結果；沒有把它描述成已擬合真資料的中介分析。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/59.svg" target="_blank" rel="noopener" aria-label="放大線性乘積分解只在指定結構與尺度下成立"><img src="assets/figures/59.svg" alt="合成線性結構中先期對中介係數2、中介對結果係數3、直接係數1。" loading="lazy"></a><figcaption>原創無交互作用、獨立外生誤差模型；不是任意兩次回歸便能識別天然中介效果。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「線性乘積、交互作用與尺度」：核對間接6、總效果7，指出交互作用與非線性如何改變分解。再用本節條件回答：加入$A M$交互作用後，CDE還一定與固定中介值$m$無關嗎？</p></div>

**練習：**加入$A M$交互作用後，CDE還一定與固定中介值$m$無關嗎？

<details><summary>展開解析</summary>

不一定。線性結果模型的CDE為$\beta_A+\beta_{AM}m$，會隨所設定中介值改變。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py mediation`。核心閱讀不需程式；模型、估計式、有限樣本結果與真實因果證據各自標示。

## 方法來源與適用界線

[原作者或正式方法來源](https://www.annualreviews.org/content/journals/10.1146/annurev-publhealth-032315-021402)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
