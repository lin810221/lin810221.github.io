# 支付利息、銀行收入與股利

收入不是準備金從天而降。

## 先理解這個問題

同銀行客戶以存款付利息，銀行減少存款負債並增加收入所形成的權益；若再支付股利或費用給本行非銀行客戶，可能增加其存款並減權益。這是簡化現金支付示例，真實財報另有應計、費用、稅與備抵，不能直接把收到利息等同最終淨利。

## 定義、單位與條件

$$
\Delta D_{\mathrm{interest}}=-i,\quad \Delta E_{\mathrm{interest}}=i;\qquad \Delta D_{\mathrm{dividend}}=d,\quad \Delta E_{\mathrm{dividend}}=-d
$$

$i,d\ge0$，暫假設同銀行直接支付、無其他費用或稅；利息不減本金，股利也不是新增放款。跨行支付需另列準備金移轉。

## 手算與情境判讀

銀行收利息3、向本行股東帳戶付股利2，合計存款減1、權益增1，準備金不變。若把兩筆都說成新存款創造或都說成本金償還，會誤判資產負債結構。

## 使用邊界與檢查

本課案例未模擬利息應計、存款付息與完整營業成本，所以不能據此估真實銀行NIM或ROE；績效單元另用已明示收入與平均分母的算例。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/12.svg" target="_blank" rel="noopener"><img src="assets/figures/12.svg" alt="利息與股利的權益、存款方向；無費用稅與應計；本金和準備金都不因這兩筆直接改變。" loading="lazy"></a><figcaption>無費用稅與應計；本金和準備金都不因這兩筆直接改變。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「利息與股利的權益、存款方向」：核對收到3再付2的合併效果。 再回答本單元問題：客戶同銀行付利息3，銀行放款本金是否減3？</p></div>

**練習：**客戶同銀行付利息3，銀行放款本金是否減3？

<details><summary>展開解析</summary>

不減。此例存款負債減3、權益增3，本金仍在；真實財報還要處理其他費用與應計。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py interest`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Bank of England：Money Creation in the Modern Economy](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy)。2014正式基礎教材，2026-12-04重新核對；放款創造存款不等於銀行可無限擴表。原稿與圖解自行撰寫。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
