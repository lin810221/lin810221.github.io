# 央行融通：增加準備金，也增加負債

流動性支援不是銀行憑空獲利。

## 先理解這個問題

央行對銀行放款時，央行增加對銀行的債權與準備金負債，銀行增加準備金資產及對央行借款負債。這可補充結算資金，卻不會在初始交易自動提高銀行權益或公眾存款。實際資格、利率、抵押與期限依各國工具而異。

## 定義、單位與條件

$$
\Delta R_b=x,\quad\Delta L_{b,\mathrm{CB}}=x,\quad\Delta A_{\mathrm{CB,loan}}=\Delta R_{\mathrm{CB,liability}}=x
$$

$x\ge0$，同一幣別；央行資產與負債各增，銀行資產與負債各增。這裡不包含補貼、利息或損失承擔轉移，不能稱作增加同額資本。

## 手算與情境判讀

A向央行借20，準備金增20、借款增20，基數增20，教學廣義量初始不變。日後用準備金還5，央行貸款與準備金負債同減5，銀行借款與準備金同減。

## 使用邊界與檢查

BankBench用正權益與足額抵押作玩具資格條件，不能據此判定真實銀行是否具償付能力或符合某項緊急融通。流動性支援與重建資本、處置損失分開。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener"><img src="assets/figures/18.svg" alt="央行借20：多準備金，也多借款；兩側資產負債成對增加；10%折減需占用約22.222證券，不可重複出售。" loading="lazy"></a><figcaption>兩側資產負債成對增加；10%折減需占用約22.222證券，不可重複出售。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「央行借20：多準備金，也多借款」：確認權益不增加，並另核對擔保占用。 再回答本單元問題：央行借銀行20，銀行權益會自動增加20嗎？</p></div>

**練習：**央行借銀行20，銀行權益會自動增加20嗎？

<details><summary>展開解析</summary>

不會。銀行多了20準備金，也多了20借款；初始權益不變，後續利息或損失需另算。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py cb-loan`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Federal Reserve：Interest on Reserve Balances FAQ](https://www.federalreserve.gov/monetarypolicy/iorb-faqs.htm)。查核美國充裕準備金下的管理利率框架；制度例子不是臺灣操作規則，也未引用當日政策利率。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
