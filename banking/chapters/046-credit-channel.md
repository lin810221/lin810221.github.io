# 信用、抵押與銀行資產負債表傳導

相同利率下，借款數量與資格也可能改變。

## 先理解這個問題

政策和景氣可改變借款人的抵押價值、現金流及違約風險，也會影響銀行資本和資金能力。信用傳導不只表現在報價，還可能表現在核貸標準、額度、期限與是否續借。看不到利率大幅變動，不代表融資條件沒有收緊。

## 定義、單位與條件

$$
\mathrm{LTV}=\frac{\mathrm{Loan}}{\mathrm{Collateral\ value}},\qquad V_{\mathrm{collateral}}>0
$$

LTV為指定時點貸款相對抵押價值，估值與貸款範圍須相容。它不是唯一授信條件，收入、現金流、保證與法規也重要；價值變動不代表貸款本金自動同幅變動。

## 手算與情境判讀

貸款80、抵押100，LTV80%；抵押跌到80而本金未還，LTV升100%。銀行可能要求補擔保或減少新貸，即使合約利率還沒重設。

## 使用邊界與檢查

本課示範不給個人房貸成數建議，也不把LTV當臺灣所有貸款法定上限。資料分析要區分申請需求下降與銀行供給收緊，否則放款量變動無法識別哪一邊在動。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/35.svg" target="_blank" rel="noopener"><img src="assets/figures/35.svg" alt="抵押跌價使LTV上升；本金不變，價值100→80使LTV80%→100%；不是法定成數建議。" loading="lazy"></a><figcaption>本金不變，價值100→80使LTV80%→100%；不是法定成數建議。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「抵押跌價使LTV上升」：保持貸款80不變，沿抵押價值讀比率。 再回答本單元問題：放款變少，能直接說銀行供給信用變少嗎？</p></div>

**練習：**放款變少，能直接說銀行供給信用變少嗎？

<details><summary>展開解析</summary>

不能。可能是借款需求下降、核貸變嚴或兩者同時改變；需要相容資訊與識別策略。

</details>

## 來源與適用範圍

[ECB：Transmission Mechanism of Monetary Policy](https://www.ecb.europa.eu/mopo/intro/transmission/html/index.en.html)。正式傳導機制資料；政策到物價有長短不一且不確定的時滯，不用單一相關證明因果。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
