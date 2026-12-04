# 為什麼需要衍生商品

先找原本的風險，再看契約如何改變它。

## 先理解這個問題

航空公司怕燃油上漲，農戶怕收成售價下跌，出口商怕外幣貶值。衍生商品把價格變動連到契約付款，讓不同參與者交換風險。它本身不生產燃油或消除天災，也不因名稱叫避險就自然降低全部風險。學習時先畫出沒有衍生商品的營運現金，再加入工具，最後比較合併結果。

## 定義、單位與條件

$$
\Pi_{\mathrm{total}}=\Pi_{\mathrm{business}}+\Pi_{\mathrm{hedge}}-C_{\mathrm{execution}}
$$

$\Pi$ 是同一期間、同一幣別的損益，$C_{\mathrm{execution}}\ge0$ 是明列的執行成本；不同時點的現金必須先移到共同日期。這是帳目分解，不是收益模型。

## 手算與情境判讀

假設原料漲價使營運少賺20，避險工具賺18，費用1，合計仍減少3。工具有獲利，代表抵銷了部分營運衝擊，不代表公司獲得18的額外無風險收益。

## 使用邊界與檢查

課程依序建立契約、定價、敏感度、資金與治理。每次問「有效嗎」都要指定對象、期間、風險及成本；本課所有金額與路徑是原創教學假設，不能用來推算個人投資報酬。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/01.svg" target="_blank" rel="noopener"><img src="assets/figures/01.svg" alt="先有曝險，再有工具；三步驟是分析順序，沒有消除所有風險。" loading="lazy"></a><figcaption>三步驟是分析順序，沒有消除所有風險。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「先有曝險，再有工具」：沿箭頭找出工具改變哪一筆現金。 再回答本單元問題：工具賺18而營運損20，能說避險失敗嗎？</p></div>

**練習：**工具賺18而營運損20，能說避險失敗嗎？

<details><summary>展開解析</summary>

不能只看工具或零殘差。需對照事前目標、合併損失、成本與可接受的基差；本例含費仍損3。

</details>

## 來源與適用範圍

[CFTC：Economic Purpose of Futures Markets](https://www.cftc.gov/LearnAndProtect/EducationCenter/economicpurpose)。核對價格發現、風險轉移及逐日結算；定價機制不保證個人報酬或資金充足。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
