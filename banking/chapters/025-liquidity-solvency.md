# 流動性和償付能力的兩個維度

付款缺口與負淨值不能用同一個詞帶過。

## 先理解這個問題

流動性問能否在到期及時付款，償付能力則關心適當估值的資產是否足以支持負債。兩者可以互相惡化：缺現金迫使折價出售，出售損失再削弱資本，市場信心下降後又可能流失存款。分開起點，才能看出傳染機制。

## 定義、單位與條件

$$
E=A-L,\qquad U=\max(\mathrm{due\ cash}-\mathrm{available\ cash},0)
$$

$E$ 的解讀依估值與負債範圍，$U$ 是指定時點資金缺口。$E<0$ 為本課負帳面權益旗標，不等於已完成法律或前瞻經濟償付能力判定。

## 手算與情境判讀

資產700、負債620、可用現金20、立即需付50，權益正80但缺30；另一銀行資產600、負債620、現金100，即使可付50，權益仍負20。

## 使用邊界與檢查

BankBench分開顯示已付、未付與權益，不以任一欄綠色代替全面安全。負權益情境不自動獲央行借款，模型亦不代表正式處置、停業或存保支付流程。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/19.svg" target="_blank" rel="noopener"><img src="assets/figures/19.svg" alt="流動性與負權益是兩個座標；正帳面權益不等於完整經濟償付判定，付款足額也不等於合法正常營業。" loading="lazy"></a><figcaption>正帳面權益不等於完整經濟償付判定，付款足額也不等於合法正常營業。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「流動性與負權益是兩個座標」：找出現金多但淨值為負的象限。 再回答本單元問題：有100現金的銀行是否一定具有正淨值？</p></div>

**練習：**有100現金的銀行是否一定具有正淨值？

<details><summary>展開解析</summary>

不一定。仍要比較全部相容資產與負債；現金只能回答部分即時付款問題。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py stress`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Federal Reserve：SVB Review, Key Takeaways](https://www.federalreserve.gov/publications/2023-April-SVB-Key-Takeaways.htm)。2023官方事後檢討，區分管理、存款集中、利率與監督；不用本課合成案例重現或歸因實際銀行。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
