# 成交、確認、結算與作業風險

模型之外，錯口數與錯付款也能造成重大損失。

## 先理解這個問題

一筆交易從詢價、授權、成交、確認、估值、追繳到終止有多個交接。應由獨立流程核對對手、幣別、方向、乘數、到期與付款，避免交易者自行建立、估價、對帳再批准所有步驟。資料異常也需有暫停與人工核對機制。

## 定義、單位與條件

$$
\mathrm{Position}_{t}=\mathrm{Position}_{t-1}+\mathrm{confirmed\ trades}_{t}-\mathrm{terminated\ trades}_{t}
$$

加減項都用含方向的相同契約單位，且只納入已確認狀態；取消、轉倉與到期另有清楚事件。式子為部位對帳，不是只憑未確認交易訊息就能執行付款。

## 手算與情境判讀

若期初空5口、今天確認買回2口，期末應空3口。把買回誤記賣出會變空7口，即使定價公式完全正確，風險也會翻倍以上。

## 使用邊界與檢查

教材所有程式不連券商、不下單、不保存輸入。若未來接真實系統，要另建身份、權限、稽核、重送冪等與結算控制；不能把教學計算器直接當交易後台。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/54.svg" target="_blank" rel="noopener"><img src="assets/figures/54.svg" alt="經濟避險、會計與作業分工；數學抵銷不等於取得會計資格；正確定價不取代交易授權。" loading="lazy"></a><figcaption>數學抵銷不等於取得會計資格；正確定價不取代交易授權。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「經濟避險、會計與作業分工」：指出哪一欄不能由公式自動核准。 再回答本單元問題：公式測試全過，為何仍需獨立部位對帳？</p></div>

**練習：**公式測試全過，為何仍需獨立部位對帳？

<details><summary>展開解析</summary>

公式正確無法阻止方向、口數、幣別或重複成交記錄錯誤；對帳驗證的是實際義務與系統狀態。

</details>

## 來源與適用範圍

[CME：Margin, Know What Is Needed](https://www.cmegroup.com/education/courses/introduction-to-futures/margin-know-what-is-needed)。官方交易教育核對初始、維持與補款概念；教材保證金全為假設，實際規則、時點及券商加收另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
