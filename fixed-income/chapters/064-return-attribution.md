# 債券績效：現金、曲線、信用與殘差

歸因先定規則，不能把近似分項當精確恆等式。

## 先算真正總損益

無外部流量時，以同口徑期初全價、期末全價、實收票息及未反映成本計算。若有投入或提款，先依目的處理流量，再作績效比較；基準和部位亦需同幣別、期間及費後定義。
## 分解與殘差

給定明確carry、roll、曲線及利差模型後，可把未解釋部分定為殘差：

$$\Pi_{total}=\Pi_{carry}+\Pi_{roll}+\Pi_{curve}+\Pi_{spread}-Costs+Residual.$$

各項都為同期間金額且不重算。例合併carry和roll為4、曲線負3、利差負2、費用1、殘差0.5，總負1.5。這是所定分解，不代表每項獨立或唯一。
## 非線性與順序

曲線和利差同時變動有交叉項，先改曲線或先改利差也可能改分配。用duration及convexity近似時，高階、資料與現金誤差應保留殘差，而不是偷偷塞進某個看起來有利的分類。
## 本課界線

BondBench只做瞬時同日重估，報告的是資產減負債剩餘，不是持有期策略報酬或完整歸因。這個單元建立閱讀框架，未提供正式投資績效認證或真實市場帳簿。比較策略時必須同預算、同流量及同資訊時點。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/48.svg" target="_blank" rel="noopener" aria-label="放大現金配對與期間配對不同"><img src="assets/figures/48.svg" alt="現金配對與期間配對不同。案例零剩餘依賴確定同幣別現金及無其他差異，非真實市場總風險零。" loading="lazy"></a><figcaption>案例零剩餘依賴確定同幣別現金及無其他差異，非真實市場總風險零。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「現金配對與期間配對不同」：比較兩種配對在扭轉情境為何不同。再回答本單元問題：為何不能把瞬時BondBench結果稱為一年策略績效？</p></div>

**練習：**為何不能把瞬時BondBench結果稱為一年策略績效？

<details><summary>展開解析</summary>

沒有經過一年，也未處理持有現金、融資、費用及交易；只是同日曲線重估。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
