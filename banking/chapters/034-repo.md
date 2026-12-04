# Repo：擔保融資與haircut

同一份證券的所有權與經濟風險要按契約看。

## 先理解這個問題

Repo通常以賣出證券並約定回購的方式提供擔保融資，逆回購則是相對方視角。資產價值、折減、計息、追加與違約處理共同決定風險。不要因為有證券擔保，就把它當成完全沒有信用、流動性或操作風險。

## 定義、單位與條件

$$
P=V(1-h),\quad I=P\,r\frac{d}{B},\quad \mathrm{Repurchase\ cash}=P+I
$$

$V\ge0$ 是相容擔保價值，$0\le h<1$ 為折減，$P$ 是初始融資額，$r,d,B$ 為明示單利口徑。真實追加與回購價可受契約細節影響，不能混用折減和利率。

## 手算與情境判讀

證券100、折減2%，借得98；30天、年率4%、365基礎，利息約0.32219、回購現金約98.32219。2的差額是初始融資保護，不是把2當成每月利息。

## 使用邊界與檢查

BankBench的央行擔保放款不是法律形式完整repo；本單元另教repo的經濟結構。若將兩者比較，需保留不同交易對手、期限、資產與法律安排。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/26.svg" target="_blank" rel="noopener"><img src="assets/figures/26.svg" alt="Repo折減與利息是不同維度；僅明示單利經濟結構，未模擬完整法律repo與追加程序。" loading="lazy"></a><figcaption>僅明示單利經濟結構，未模擬完整法律repo與追加程序。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「Repo折減與利息是不同維度」：指出98本金如何來，利息從何計。 再回答本單元問題：Haircut2%等於借款利率2%嗎？</p></div>

**練習：**Haircut2%等於借款利率2%嗎？

<details><summary>展開解析</summary>

不是。Haircut決定資產價值可借多少，利率決定資金期間成本，兩者單位與用途不同。

</details>

## 來源與適用範圍

[Federal Reserve：Ample Reserves Regime Basics](https://www.federalreserve.gov/econres/notes/feds-notes/implementing-monetary-policy-in-an-ample-reserves-regime-the-basics-note-1-of-3-20200701.html)。2020正式研究筆記供操作機制說明，非宣稱當年最新政策聲明；稀缺準備金與充裕準備金分開介紹。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
