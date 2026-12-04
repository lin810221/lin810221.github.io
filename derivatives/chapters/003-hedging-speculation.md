# 避險、投機與套利如何區分

部位的用途要和原有曝險一起判斷。

## 先理解這個問題

同一口期貨對農戶可能是避險，對沒有現貨的人可能是投機。套利則要求在明確市場條件下，利用一致付款的價格差構造可執行交易；看到兩個價格不同不夠，還要能處理借券、借款、數量、交割及成本。風險降低的描述也需指定量尺，不能從一張到期圖宣稱所有時間都安全。

## 定義、單位與條件

$$
\Delta_{\mathrm{net}}=\Delta_{\mathrm{exposure}}+n\Delta_{\mathrm{instrument}}
$$

$\Delta$ 是對同一標的、同一價格單位的一階價值導數，$n$ 是含正負號的工具數量。若每口工具已含乘數，不可再次乘入；淨值接近零只控制局部一階風險。

## 手算與情境判讀

現貨部位對每單位漲價增加500，某工具每口增加50。賣出10口可使指定時點的一階淨曝險為零；但到期錯配、跳空、波動率變化與補款仍可能造成損失。

## 使用邊界與檢查

先記錄避險前的來源與大小，再記錄工具改變的風險。若交易數量遠超原曝險，超出部分可能創造新方向性風險。不得用事後賺錢反推交易當時符合避險政策。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/03.svg" target="_blank" rel="noopener"><img src="assets/figures/03.svg" alt="名目、權利金與保證金不是一件事；不可用初始現金取代所有情境的損失上限。" loading="lazy"></a><figcaption>不可用初始現金取代所有情境的損失上限。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「名目、權利金與保證金不是一件事」：說出每欄所衡量的東西。 再回答本單元問題：Delta歸零是否代表完全避險？</p></div>

**練習：**Delta歸零是否代表完全避險？

<details><summary>展開解析</summary>

不代表。它是特定時點與模型下的一階條件；Gamma、Vega、基差、資金和交易對手風險仍需各自檢查。

</details>

## 來源與適用範圍

[CFTC：Economic Purpose of Futures Markets](https://www.cftc.gov/LearnAndProtect/EducationCenter/economicpurpose)。核對價格發現、風險轉移及逐日結算；定價機制不保證個人報酬或資金充足。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
