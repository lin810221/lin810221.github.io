# 公開市場操作、買賣與暫時融通

永久買進和到期回收的交易路徑不同。

## 先理解這個問題

央行可透過資產買賣、附買回或其他工具調節準備金。向銀行買入資產通常改變其資產組合，對銀行放款則增加其借款負債。操作期限、交易對手與擔保決定未來現金，不能只看央行資產負債表總額增加就稱同一種政策。

## 定義、單位與條件

$$
\Delta R_{\mathrm{system}}=\mathrm{injections}-\mathrm{absorptions}+\mathrm{autonomous\ factors}
$$

這是同期間準備金變動的調節框架，各項按正式制度分類，自主因素可包括其他央行負債變動。不能把銀行間借款列為系統新增準備金，也不能漏掉到期回收。

## 手算與情境判讀

央行先借銀行20再收回5，其他不變時準備金淨增15；若公眾同時提現10，本課準備金再減10，但通貨增加，貨幣基數不會因形式轉換同減10。

## 使用邊界與檢查

BankBench記錄央行債權、準備金負債及銀行借款的相對變動，不模擬正式招標、利率形成或政策反應。每筆操作應標明是否有到期與如何反向結清。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/33.svg" target="_blank" rel="noopener"><img src="assets/figures/33.svg" alt="公開操作要列回收與交易對手；QE與QT和融通不是同一工具；未估後續放款或物價效果。" loading="lazy"></a><figcaption>QE與QT和融通不是同一工具；未估後續放款或物價效果。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「公開操作要列回收與交易對手」：比較央行借款和向銀行買證券。 再回答本單元問題：央行融通到期收回5，為何要列入準備金調節？</p></div>

**練習：**央行融通到期收回5，為何要列入準備金調節？

<details><summary>展開解析</summary>

還款會減銀行準備金及央行準備金負債；只看先前注入20而漏回收，會高估仍在體系中的準備金。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py cb-loan`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Federal Reserve：Interest on Reserve Balances FAQ](https://www.federalreserve.gov/monetarypolicy/iorb-faqs.htm)。查核美國充裕準備金下的管理利率框架；制度例子不是臺灣操作規則，也未引用當日政策利率。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
