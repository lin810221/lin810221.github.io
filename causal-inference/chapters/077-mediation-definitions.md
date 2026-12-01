# 總效果、控制直接與天然中介效果

同名的直接與間接需明確寫出反事實定義，不能只靠路徑圖猜。

## 先引入中介反事實
令$M(a)$是處置下中介，$Y(a,m)$是同時設定處置與中介的結果。若具有適當組合一致性，總效果為$\mathbb E[Y(1,M(1))-Y(0,M(0))]$。固定中介值$m$的控制直接效果是
$$
\operatorname{CDE}(m)=\mathbb E[Y(1,m)-Y(0,m)].
$$
對某些中介值的介入是否有明確科學意義，也需要說明。
## 一組天然分解
本課定義pure natural direct與total natural indirect為
$$
\operatorname{NDE}=\mathbb E[Y(1,M(0))-Y(0,M(0))],
$$
$$
\operatorname{NIE}=\mathbb E[Y(1,M(1))-Y(1,M(0))].
$$
在這組定義下兩者相加得到總效果；其他天然分解選擇的基準不同，有交互作用時數值也可能不同。$Y(1,M(0))$涉及不同處置世界的嵌套，不是同一位受試者可以直接同時觀察的兩欄。
定義效果不代表已識別。即使處置隨機，中介通常沒有被隨機設定，仍可能有中介到結果的混淆。不能只把總效果回歸加入M後的A係數叫NDE，或把兩係數乘積叫任意尺度的NIE。下一節會列出中介公式所需條件。

## 讀圖練習與解析

<figure class="ci-figure"><a href="assets/figures/58.svg" target="_blank" rel="noopener" aria-label="放大中介效果先定義要固定哪一個反事實"><img src="assets/figures/58.svg" alt="控制直接效果固定M，天然效果則涉及另一處置狀態下的中介值。" loading="lazy"></a><figcaption>此處的直接與間接是中介定義，與干擾研究中的直接／間接效應用語不同。</figcaption></figure>

<div class="ci-task"><strong>讀圖任務</strong><p>「總效果、控制直接與天然中介效果」：指出跨世界嵌套出現在哪裡，說明為何不能只看兩個回歸係數。再用本節條件回答：RCT隨機化了A，就自動隨機化了中介M並識別NDE嗎？</p></div>

**練習：**RCT隨機化了A，就自動隨機化了中介M並識別NDE嗎？

<details><summary>展開解析</summary>

沒有。M仍可能受結果相關因素影響，天然嵌套還需額外識別與跨世界等條件。

</details>

## 方法來源與適用界線

[原作者或正式方法來源](https://www.annualreviews.org/content/journals/10.1146/annurev-publhealth-032315-021402)；查核2026-12-01，文獻原始年份、線上修訂與本次實測分開記錄，見[來源與驗證](#096-sources)。本文為原創整理與算例，非來源翻譯。因果結論需本節識別條件，不能由程式成功或診斷通過取代。
