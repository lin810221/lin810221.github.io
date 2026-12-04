# 急售與資本侵蝕

換到現金的同時，可能認列損失。

## 先理解這個問題

銀行為滿足支付需求而出售資產，若只能以折價成交，資產轉現金同時會降低權益。市場上多家一起賣，還可能影響價格與擔保能力，形成回饋。教學需分清出售面額、實收現金與損失，不把全部售款叫盈利。

## 定義、單位與條件

$$
\mathrm{Proceeds}=qp,\quad \mathrm{Loss}=q(1-p),\quad \Delta E=-q(1-p)
$$

$q\ge0$ 為帳面每單位1的資產數量，$0\le p\le1$ 為相對帳面的售價；本式假設未先備抵或重估且無費用。出售高於帳面則改為收益，本課壓力固定用0.8。

## 手算與情境判讀

出售帳面50、售價0.8，得到40現金、損10，權益減10。買方若在另一家銀行用存款付款，準備金在銀行間移轉，不會因此增加系統準備金。

## 使用邊界與檢查

BankBench買方現金及賣方未抵押庫存都有限，不能賣不存在或重複抵押的資產。案例固定價格未模擬內生衝擊，不能稱完整系統性火售或危機傳染模型。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/44.svg" target="_blank" rel="noopener"><img src="assets/figures/44.svg" alt="急售把資產換現金，也侵蝕權益；無費用與先前重估；買方資金有限，不能重複賣已抵押資產。" loading="lazy"></a><figcaption>無費用與先前重估；買方資金有限，不能重複賣已抵押資產。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「急售把資產換現金，也侵蝕權益」：分清帳面50、售款40與損失10。 再回答本單元問題：賣掉帳面50收40，能把40全記成利潤嗎？</p></div>

**練習：**賣掉帳面50收40，能把40全記成利潤嗎？

<details><summary>展開解析</summary>

不能。資產原帳面50同時移出，未先重估的簡例是損失10，並取得40結算資金。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py sale`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Federal Reserve：SVB Review, Key Takeaways](https://www.federalreserve.gov/publications/2023-April-SVB-Key-Takeaways.htm)。2023官方事後檢討，區分管理、存款集中、利率與監督；不用本課合成案例重現或歸因實際銀行。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
