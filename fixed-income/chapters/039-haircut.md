# Haircut、槓桿與補款

擔保品小跌幅也可能造成大的自有資金壓力。

## 初始資金

擔保品價值 $V>0$、折減比率 $0\leq h\leq1$，本課以：

$$L=(1-h)V,\quad E=hV.$$

資產100、haircut5%，借95、自有5；這是初始簡化，不含其他費用或信用限制。haircut2%不表示最大損失只有2%。
## 維持原折減的補款

若貸款暫不變、擔保品跌到 $V'$，以現金還款降低借款以維持同haircut，所需金額為：

$$Cash_{\mathrm{paydown}}=\max\{0,L-(1-h)V'\}.$$

初始100、h2%、借98，資產跌至95，需現金還4.9。若改以補證券方式，金額定義不同；利息及追加haircut也需另計。
## 連鎖壓力

價格下降、haircut提高及續借困難可能同時發生，被迫出售又改變損失。即使預期到期可收回本金，中途仍可能沒有資金維持部位，不能只用持有到期論述忽略融資。
## 政策與算例

記錄可動用現金、合格擔保、集中度及到期，壓力時看現金而不只看淨值。互動面板顯示所定條件下資金需求，不代表券商必然提供融資、同意haircut或允許欠款；真實契約和限額是額外證據。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/30.svg" target="_blank" rel="noopener" aria-label="放大價格下跌帶來現金還款"><img src="assets/figures/30.svg" alt="價格下跌帶來現金還款。原借98，這是現金還款方式；補證券價值是另一個定義。" loading="lazy"></a><figcaption>原借98，這是現金還款方式；補證券價值是另一個定義。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「價格下跌帶來現金還款」：找出跌到95時需求4.9。再回答本單元問題：100擔保、2%haircut、借98，跌至95，同haircut現金還款需求？</p></div>

**練習：**100擔保、2%haircut、借98，跌至95，同haircut現金還款需求？

<details><summary>展開解析</summary>

4.9；這是現金還款方式，不是需補證券價值的同一數字。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py repo`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[Federal Reserve：Proportionate Margining for Repo](https://www.federalreserve.gov/econres/notes/feds-notes/proportionate-margining-for-repo-transactions-20250214.html)。官方研究說明融資、擔保與haircut機制；本課不採其樣本統計作市場預測。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
