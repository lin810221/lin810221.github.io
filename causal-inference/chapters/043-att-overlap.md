# ATT權重與重疊族群效果

不同權重函數對應不同目標，不能把所有加權結果都叫ATE。

## ATT保留處置者分布
在相應識別和支持下，處置者權重1，對照使用傾向勝算$e(X)/(1-e(X))$。常用Hájek形式為
$$
\hat\tau_{\rm ATT}=\bar Y_1-
\frac{\sum_i(1-A_i)\hat e_iY_i/(1-\hat e_i)}{\sum_i(1-A_i)\hat e_i/(1-\hat e_i)}.
$$
它要讓對照代表處置者，而非讓兩臂都代表原全體。若處置者某區完全沒有對照，仍無法只靠有限權重處理。
## 重疊權重與ATO
重疊權重對處置者取$1-e(X)$、對照取$e(X)$，對應目標基線密度正比於原密度乘$e(X)(1-e(X))$。因此
$$
\tau_{\rm ATO}=\frac{\mathbb E[e(X)(1-e(X))\tau(X)]}{\mathbb E[e(X)(1-e(X))]}.
$$
此目標強調兩種處置都相對可能的區域，權重有界，但它不是原全體ATE。本課四層合成族群的ATE為1.75、ATT約2.044、ATO約1.848，差別可從已知效果異質與目標質量直接推導。
不能依哪個結果顯著就選哪種目標；應先說科學或政策問題為何關心接受者或重疊者。有限估計還需分數模型、支持和適當推論，權重有界並不取消可交換性責任。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/33.svg" target="_blank" rel="noopener" aria-label="放大重疊加權強調兩種處置都較可能的基線層"><img src="assets/figures/33.svg" alt="四個基線層的重疊目標質量與原本等比例族群不同。" loading="lazy"></a><figcaption>重疊權重有界，不表示未測混淆消失；它選擇了另一個明列的因果平均對象。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「ATT權重與重疊族群效果」：比較各柱與四分之一，再指出ATO為何不必等於ATE。再用本節條件回答：重疊權重避免很大的逆機率，是否仍自動估原全體ATE？</p></div>

**練習：**重疊權重避免很大的逆機率，是否仍自動估原全體ATE？

<details><summary>展開解析</summary>

不會。它通常改估ATO；在效果異質時ATO可與ATE不同，需清楚命名目標。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py ipw`。核心閱讀不需程式；模型、估計式、有限樣本結果與真實因果證據各自標示。

## 方法來源與適用界線

[原作者或正式方法來源](https://miguelhernan.org/whatifbook)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
