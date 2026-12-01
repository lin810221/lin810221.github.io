# 未測混淆敏感度與遺漏變數偏差

敏感度問需要多大的偏離才改變解釋，不是宣稱已測得那個未觀察因素。

## 線性模型中的偏差方向
在合適線性結構中，若結果含$\gamma U$但回歸只控制$A,X$，以對$X$殘差化的$A^\perp,U^\perp$表示，遺漏偏差可寫成
$$
\tilde\beta_A-\beta_A=\gamma\frac{\operatorname{Cov}(A^\perp,U^\perp)}{\operatorname{Var}(A^\perp)}.
$$
例如結果作用$\gamma=2$、殘差協方差0.1、處置殘差變異0.5，偏差為0.4。這是指定線性均值模型的代數，不是任意logistic或機器學習的通用公式。
## 強度、基準與替代假說
部分$R^2$可表達加入$U$後的剩餘解釋力，例如
$$
R^2_{Y\sim U\mid A,X}=1-
\frac{\operatorname{RSS}(Y\sim A,X,U)}{\operatorname{RSS}(Y\sim A,X)}.
$$
它提供一種尺度來比較假設中的未測關聯，但未測$U$的強度不是由同一份已觀察資料直接估出。用已測基線作benchmark也要論證為何能限制未測因素，不能以「所有已測都很小」斷言所有未測也小。
敏感度要列出假設範圍、方向、科學理由及對點估計或區間的影響。未測混淆、測量錯誤、選樣、模型錯置與多重選擇是不同問題，一個偏差參數不能自動涵蓋全部。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/64.svg" target="_blank" rel="noopener" aria-label="放大敏感度分析量化需要多強的未測混淆"><img src="assets/figures/64.svg" alt="在明列風險比偏差因子下，未測關聯強度增大會讓原RR2的下界往虛無靠近。" loading="lazy"></a><figcaption>E-value約3.414只量化指定未測混淆情境；不是因果真實機率或所有偏差的總防護。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「未測混淆敏感度與遺漏變數偏差」：找出何時可將RR2解釋到1，並列出此模型沒涵蓋的其他偏差。再用本節條件回答：以一個已測變數的部分$R^2$作基準，就證明所有未測混淆不會更強嗎？</p></div>

**練習：**以一個已測變數的部分$R^2$作基準，就證明所有未測混淆不會更強嗎？

<details><summary>展開解析</summary>

不能。benchmark到未測因素的限制仍需領域和結構假設；敏感度不是測到真實未測變數。

</details>

## 方法來源與適用界線

[原作者或正式方法來源](https://carloscinelli.com/files/Cinelli%20and%20Hazlett%20-%20Making%20Sense%20of%20Sensitivity.pdf)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
