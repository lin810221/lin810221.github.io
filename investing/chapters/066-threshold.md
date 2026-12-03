# 偏離門檻與觸發規則

百分點、相對百分比與觀察頻率要寫清楚。

## 絕對權重偏離

$$d=\max_i|w_i-w_i^*|.$$

$w_i$是觀察時目前權重，$w_i^*$是目標，兩者長倉且各合計一。本課門檻0.05代表5個百分點，目標60%而目前66%，偏離6點會觸發；嚴格大於門檻才動作，等於5點不觸發。
## 相對門檻不同

$$d_i^{rel}=\frac{|w_i-w_i^*|}{w_i^*}.$$

要求該目標正。目標60%、目前63%，絕對偏離3點、相對5%。目標零不能直接算相對偏離；小目標也會放大相對百分比。不能只寫「偏離5%」而未說是哪種定義。
## 觀察與交易頻率

每日與每月檢查可能觸發不同，資料成本與實作也不同。PortfolioBench只在月初流量後觀察，超過5點就一次回全部目標，並計自籌費用；沒有實作區間邊界部分回補或日內監控。
## 避免規則漂移

政策若有最大交易量、最小單位或禁止賣出，要另定優先序，不能讓程式默默修改。記錄觸發、沒觸發與未能完成的理由，並對成本作敏感度。門檻是一種維護設計，不代表可以預測轉折或保證低買高賣成功。

## 圖解與實作任務

<figure class="iv-figure"><a href="assets/figures/50.svg" target="_blank" rel="noopener" aria-label="放大絕對與相對偏離不是同一數字"><img src="assets/figures/50.svg" alt="長條圖：絕對與相對偏離不是同一數字。絕對偏離為3；相對目標偏離為5" loading="lazy"></a><figcaption>目標60%、目前63%；前者單位是百分點，後者是百分比。</figcaption></figure>

<div class="iv-task"><strong>讀圖任務</strong><p>讀「絕對與相對偏離不是同一數字」：讀出金額與方向，對照本節公式，指出結果依賴哪些條件。再回答本單元問題：目標60%、目前63%，是偏離3%還是5%？</p></div>

**練習：**目標60%、目前63%，是偏離3%還是5%？

<details><summary>展開解析</summary>

絕對偏離3個百分點，相對目標偏離5%；兩種門檻不可混用。

</details>

## 來源與使用邊界

[Investor.gov：Asset Allocation, Diversification, Rebalancing](https://www.investor.gov/additional-resources/general-resources/publications-research/info-sheets/beginners-guide-asset)。通用原則；分散不保證不虧損，配置依目標與限制而異。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定商品推薦或正式稅務計算。閱讀實際產品仍須核對當期公開說明書、交易限制與自身資金責任。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
