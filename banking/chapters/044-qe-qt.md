# QE與QT：交易對手改變存款效果

準備金增加不等於銀行被迫同額放款。

## 先理解這個問題

央行向銀行買證券時，銀行用證券換準備金，初始公眾存款未必增加；向非銀行買入並經其銀行帳戶付款時，銀行準備金和非銀行存款可同增。兩者都能增加央行資產與準備金負債，但廣義貨幣效果取決於交易對手與後續行為。

## 定義、單位與條件

$$
\mathrm{QE}_{\mathrm{bank}}:\ \Delta R=x,\ \Delta D=0;\qquad \mathrm{QE}_{\mathrm{nonbank}}:\ \Delta R=\Delta D=x
$$

$x\ge0$，本課按面額買入、無費用與估值差，非銀行賣方存款在參與銀行。QT示範為相反出售交易；現實資產到期、政府現金與再投資安排可能有不同時序。

## 手算與情境判讀

同樣買20，向銀行買只把證券換成20準備金；向非銀行買還可讓公眾存款增20。這不是非銀行因此多20淨財富，它同時交出了證券，資產形式改變。

## 使用邊界與檢查

QE可能影響期限溢酬、資產配置、預期及信用條件，但不保證貸款或物價同幅增加。BankBench的QE和QT是機械交易展示，未估政策效果、財政融資或真實市場反應。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/33.svg" target="_blank" rel="noopener"><img src="assets/figures/33.svg" alt="公開操作要列回收與交易對手；QE與QT和融通不是同一工具；未估後續放款或物價效果。" loading="lazy"></a><figcaption>QE與QT和融通不是同一工具；未估後續放款或物價效果。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「公開操作要列回收與交易對手」：比較央行借款和向銀行買證券。 再回答本單元問題：兩筆QE都增準備金20，存款也都必增20嗎？</p></div>

**練習：**兩筆QE都增準備金20，存款也都必增20嗎？

<details><summary>展開解析</summary>

不一定。向銀行買資產與向非銀行經存款帳戶付款的初始效果不同，要看交易對手和相對科目。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py qe-nonbank`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Bank of England：Money Creation in the Modern Economy](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy)。2014正式基礎教材，2026-12-04重新核對；放款創造存款不等於銀行可無限擴表。原稿與圖解自行撰寫。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
