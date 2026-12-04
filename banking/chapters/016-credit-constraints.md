# 銀行放款為何仍受限制

貨幣創造不是無限授信能力。

## 先理解這個問題

銀行需要願意借且有還款能力的客戶，也要評估信用損失、資金成本、資本與監理。新增貸款增加風險資產，款項流出本行又需要結算資金；即使央行整體提供準備金，個別銀行仍可能無法以可接受成本取得。不能由記帳恆等式直接推論最適授信量。

## 定義、單位與條件

$$
k_{\mathrm{after}}=\frac{E}{\mathrm{RWA}+w_Lx}
$$

$E$ 是暫固定的合格資本或明示教學權益，$w_L\ge0$ 為新增貸款風險權重，$x\ge0$。本式只示範分母擴張效果，正式RWA、資本扣除與備抵需另算，不把教學權益冒稱CET1。

## 手算與情境判讀

假設權益80、RWA400、貸款權重1，新增100後比率由20%降16%。即使放款當下不需要移轉準備金，資本約束和後續付款需求仍可能使交易不可行。

## 使用邊界與檢查

固定準備率倒數的乘數只在嚴格玩具假設下描述某種擴張上限，不是現代銀行必然機械放款路徑。觀察到的貨幣與基數比值也不能單獨識別因果方向。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/12.svg" target="_blank" rel="noopener"><img src="assets/figures/12.svg" alt="利息與股利的權益、存款方向；無費用稅與應計；本金和準備金都不因這兩筆直接改變。" loading="lazy"></a><figcaption>無費用稅與應計；本金和準備金都不因這兩筆直接改變。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「利息與股利的權益、存款方向」：核對收到3再付2的合併效果。 再回答本單元問題：準備金很多是否保證銀行一定大量放款？</p></div>

**練習：**準備金很多是否保證銀行一定大量放款？

<details><summary>展開解析</summary>

不保證。還需有合格需求、可接受收益風險、資本與營運條件；準備金是其中一項而非充分條件。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py ratios`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Bank of England：Money Creation in the Modern Economy](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy)。2014正式基礎教材，2026-12-04重新核對；放款創造存款不等於銀行可無限擴表。原稿與圖解自行撰寫。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
