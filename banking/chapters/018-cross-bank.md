# 跨行付款：存款和準備金一起移動

收款人拿到存款，收款銀行取得結算資產。

## 先理解這個問題

A的客戶付款給B的客戶，A減少客戶存款並移轉準備金，B取得準備金並增加收款人存款。整個銀行體系的存款與準備金都沒有因此增加，但個別銀行的流動性不同。這正是單一銀行無法只靠創造自家存款無限支付其他銀行的原因。

## 定義、單位與條件

$$
\Delta D_A=\Delta R_A=-x,\qquad \Delta D_B=\Delta R_B=x
$$

$x\ge0$，假設以央行準備金立即逐筆結算、無費用與透支；總存款與總準備金各自守恆。淨額或延後系統的日內時序則需另外分析。

## 手算與情境判讀

A準備金100、B80，A客戶跨行付70後，兩行準備金30與150；兩客戶存款相應移轉70。若A之後還要付50，就不能因銀行體系合計仍180而假設A已可使用B的150。

## 使用邊界與檢查

可透過同業或央行融資補結算資金，但有授信、抵押與價格條件。案例拒絕超過本行可用準備金的交易並整筆回復，不自動把整個體系資金視為本行額度。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/14.svg" target="_blank" rel="noopener"><img src="assets/figures/14.svg" alt="跨行70：兩家銀行的準備金分布；系統合計180不變，存款相應移轉70；沒有自動同業額度。" loading="lazy"></a><figcaption>系統合計180不變，存款相應移轉70；沒有自動同業額度。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「跨行70：兩家銀行的準備金分布」：找出A為何不能再無條件付50。 再回答本單元問題：系統總準備金足夠，為何A仍可能付不出款？</p></div>

**練習：**系統總準備金足夠，為何A仍可能付不出款？

<details><summary>展開解析</summary>

準備金分布在不同銀行，A需要自己可用的餘額或已確認融資；不能任意動用B的資金。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py transfer`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Bank of England：Money Creation in the Modern Economy](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy)。2014正式基礎教材，2026-12-04重新核對；放款創造存款不等於銀行可無限擴表。原稿與圖解自行撰寫。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
