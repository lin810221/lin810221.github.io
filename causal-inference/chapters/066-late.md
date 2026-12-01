# compliers、單調性與LATE推導

有效工具下的Wald平均誰，要由兩個工具狀態的接受行為決定。

## 四種潛在接受類型
以$(A(0),A(1))$區分類型：$(0,0)$ never-takers、$(1,1)$ always-takers、$(0,1)$ compliers、$(1,0)$ defiers。單調性取$A(1)\ge A(0)$，排除最後一類；它不要求每人都遵從，也不是從實際接受的一欄就能直接觀察類型。
在有效工具與相應條件下，第一階段等於complier比例，結果reduced form只留下他們的平均效果貢獻：
$$
\Delta_A=P(C),\qquad
\Delta_Y=P(C)\mathbb E[Y(1)-Y(0)\mid C],\qquad
\operatorname{LATE}=\frac{\Delta_Y}{\Delta_A}.
$$
## 原創三類族群
本課比例為always 0.2、never 0.25、compliers 0.55，個別類型平均效果為1、3、2。有效工具下第一階段0.55、reduced form1.1、Wald為2；全體ATE卻為$0.2(1)+0.25(3)+0.55(2)=2.05$。
這個差異不是IV偏誤，而是平均族群不同。另一工具改變另一批人，可能有另一個LATE；合併多工具或條件化後的目標還需額外說明。若單調性或排除失敗，原比率不再享有這個簡單complier解釋。
報告時應描述誰會因工具改變處置、該族群對政策問題是否有意義，以及外推到未被工具影響的人需要哪些新假設。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/50.svg" target="_blank" rel="noopener" aria-label="放大LATE平均的是受工具改變處置的compliers"><img src="assets/figures/50.svg" alt="合成族群含always-takers、never-takers與compliers，沒有defiers。" loading="lazy"></a><figcaption>本例LATE為2、族群ATE為2.05；即使工具完全有效，也不應把兩者直接互換。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「compliers、單調性與LATE推導」：分別寫兩個工具狀態下的處置，指出哪一類貢獻第一階段。再用本節條件回答：有效IV的LATE2和全體ATE2.05不同，是否代表估計器一定有偏？</p></div>

**練習：**有效IV的LATE2和全體ATE2.05不同，是否代表估計器一定有偏？

<details><summary>展開解析</summary>

不一定。此例兩者本來是不同族群平均；工具只透過compliers貢獻接受變化。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py iv`。核心閱讀不需程式；模型、估計式、有限樣本結果與真實因果證據各自標示。

## 方法來源與適用界線

[原作者或正式方法來源](https://doi.org/10.1080/01621459.1996.10476902)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
