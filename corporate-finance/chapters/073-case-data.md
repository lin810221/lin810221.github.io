# ValuationBench：三家公司與期初資料

虛構資料讓每個步驟都能完整公開與離線重算。

## 三種營運輪廓

maker是製造型，subscription是較低設備投入的訂閱型，expander是高投資擴張型；都只是教學原型，沒有對應真實公司。起始營收均1000，資產、債務及週轉不同，不能只比較營收就推論價值。
## 九組五年預測

每家公司有base、slowdown、improve三情境，各五年，共45列年度資料。情境同時改成長、EBIT率及假設WACC；並非市場機率。完整輸出保存於 `examples/verification`，含10份CSV、摘要及雜湊清單，讀取不需網路。
## 期初資料如何核對

製造型的期初現金100、應收150、存貨100、PPE400，資產750；應付80、借款200、權益470，兩邊平衡。營運資金170，加PPE得投入資本570；不是把所有資產都當營運資本。
## 實作方式

先看離線學習單及案例面板，再選讀程式。程式使用Python3.15.2實際執行記錄與原始碼雜湊；這證明原創規則可重現，不是審計或歷史資料回測。課程不收集財務資料、不連銀行、不要求把個人或公司機密貼入網頁。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/55.svg" target="_blank" rel="noopener" aria-label="放大三家企業：同營收，不同資本"><img src="assets/figures/55.svg" alt="三家企業：同營收，不同資本。三家期初營收皆1000；原創虛構企業，不是觀測樣本。" loading="lazy"></a><figcaption>三家期初營收皆1000；原創虛構企業，不是觀測樣本。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「三家企業：同營收，不同資本」：指出只比較營收會漏掉哪些資金需求。再回答本單元問題：三家公司、三情境、各五年，共幾列年度預測？</p></div>

**練習：**三家公司、三情境、各五年，共幾列年度預測？

<details><summary>展開解析</summary>

45列，另有9列估值與9列終值底稿；情境沒有宣稱校準機率。

</details>

## 來源與使用邊界

[CFA Institute：Diligence and Reasonable Basis](https://www.cfainstitute.org/standards/professionals/code-ethics-standards/standards-of-practice-v-a)。分析程序、資料與合理基礎；可重算不代表市場或法律認證。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
