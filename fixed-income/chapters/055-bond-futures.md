# 公債期貨、轉換因子與CTD

交割選擇權使期貨不是單一債券的簡單複製。

## 交割與轉換

公債期貨有合格交割籃子和轉換因子，賣方可依規則選擇交割。對每100面額的簡化報價，期貨價 $Q_F$、轉換因子 $CF$與適用應計息 $AI$，發票金額形式為：

$$\mathrm{Invoice}=Q_F\,\mathrm{CF}+\mathrm{AI}.$$

報價110、因子0.9、應計1，對應100。正式總額還要乘契約面額倍率、核對日期，不能以這個100當每口全部金額。
## 最便宜可交割

CTD是綜合現券價格、轉換因子、應計及持有融資等條件下的交割經濟選擇，不是單看票息最低或淨價最便宜。CTD可能隨利率、基差和融資改變，造成避險敏感度變動。
## 風險比例近似

在同一契約面額已換算一致、CTD不變等簡化下：

$$DV01_{fut}\approx\frac{DV01_{CTD}}{CF}.$$

CTD每契約對應DV01為60、因子0.8，期貨約75。不能拿每100面額的60直接配每口期貨而漏倍率。
## 本課邊界

這裡用假設數字教invoice、CTD與避險，沒有真實交割籃子選擇器、融資路徑或交易執行。正式CME轉換因子和合約規則須當期查核；中央利率避險後仍需管基差、交割選擇權與保證金。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener" aria-label="放大CTD、轉換因子與每口風險"><img src="assets/figures/42.svg" alt="CTD、轉換因子與每口風險。假想同倍率且CTD固定；未建真實交割籃子或成交模型。" loading="lazy"></a><figcaption>假想同倍率且CTD固定；未建真實交割籃子或成交模型。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「CTD、轉換因子與每口風險」：指出每100面額和每口不可直接混加。再回答本單元問題：CTD同契約面額DV01為60、因子0.8，期貨近似DV01？</p></div>

**練習：**CTD同契約面額DV01為60、因子0.8，期貨近似DV01？

<details><summary>展開解析</summary>

75，仍要核對CTD穩定及面額倍率等假設。

</details>

## 來源與使用邊界

[CME：Treasury Futures Conversion Factors](https://www.cmegroup.com/trading/interest-rates/us-treasury-futures-conversion-factor-lookup-tables.html)。轉換因子與交割籃子需查當期合約；沒有使用真實CTD或合約價格。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
