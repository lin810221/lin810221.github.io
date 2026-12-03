# FIFO與加權平均：成本公式不是物流規則

相同購入和售出量，不同成本分配會改變期末存貨與本期毛利。

## 先進先出

FIFO把較早成本先分配到已售商品；它是成本公式，不要求每件實物真的如此出貨。個別辨認適合特定不互換項目，互換性存貨依適用規定選方法；IFRS下不能把美國教材中的LIFO當成同樣可選。

$$COGS_{FIFO}=\sum_j c_j\min\left(q_j,\max\left(0,q_s-\sum_{h<j}q_h\right)\right).$$

批次依購入先後排列，$q_j>0$為件數、$c_j\ge0$為成本，$q_s$為不超過可用總件數的售出量。先100件單價10，再100件單價14，賣120件，成本為1280。此式假設全部購入可用後才出售，無退貨或其他變動。

## 期間加權平均

$$\bar c=\frac{\sum_jq_jc_j}{\sum_jq_j},\quad COGS=q_s\bar c,\quad Inv_1=(Q-q_s)\bar c.$$

$q_j$為各批正數數量，$c_j\ge0$為單位成本，$Q=\sum_jq_j$，$0\le q_s\le Q$為售出量。本例先把全部購入視為可供出售後才銷售；逐次移動平均遇到交錯進銷貨時須另重算，不能套同一期間總平均。

## 可重算的差異

先買一百件每件十元，再買一百件每件十四元，後售一百二十件。FIFO成本1,280、期末1,120；期間平均單位十二元，成本1,440、期末960。兩者成本加期末都等於可供出售2,400，不會憑空創造資源。

## 比較的限制

方法、價格走勢及存貨結構會影響毛利，不能只因FIFO當期較高就斷定效率更好。查政策是否一致與是否適當變更，再看跌價和盤差。試算器僅處理明示順序與無退貨、耗損的教學數量。

## 圖解與自測

<figure class="ac-figure"><a href="assets/figures/26.svg" target="_blank" rel="noopener" aria-label="放大FIFO與加權平均成本"><img src="assets/figures/26.svg" alt="長條比較：FIFO與加權平均成本。FIFO銷貨為1280；平均銷貨為1440；FIFO期末為1120；平均期末為960" loading="lazy"></a><figcaption>先買100件單價10，再買100件單價14，全部可用後賣120件；不含期中移動平均。</figcaption></figure>

<div class="ac-task"><strong>讀圖任務</strong><p>先讀「FIFO與加權平均成本」。讀出各項金額及方向，說明差異如何影響報表。把觀察用來回答：FIFO與平均法哪個一定讓利潤更高？</p></div>

**練習：**FIFO與平均法哪個一定讓利潤更高？

<details><summary>展開解析</summary>

沒有無條件答案，需看價格及交易順序；本例成本上升時FIFO成本較低，但不能推廣到所有情況。

</details>

## 選讀：獨立重算

核心閱讀不需程式。完整解壓程式包，在 `examples` 執行 `python run_examples.py inventory`。本課案例與計算器使用明示假設，並非真實公司的ERP、報稅、查核或準則遵循驗收。

## 來源與判讀界線

[IFRS：IAS 2](https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/)。成本與淨變現價值及成本公式，與實體出貨順序分開。查核2026-12-03。原稿、圖解及金額為本課原創；不得把教學情境當公司實際會計政策。正式判斷還需交易證據、適用準則、報導期間與當地認可版本。[來源、年度與限制](#080-sources)。
