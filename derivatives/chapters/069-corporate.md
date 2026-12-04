# 企業匯率、原料與利率避險

目標是控制營運不確定性，不是讓工具單獨賺錢。

## 先理解這個問題

企業先盤點收付款幣別、金額、日期與自然抵銷，再決定工具。預計交易可能取消，若工具數量固定而原曝險消失，就可能留下新的投機部位。避險政策應指定哪些風險要承擔、哪些要降低，以及如何處理預測誤差。

## 定義、單位與條件

$$
E_{\mathrm{net},t}=E_{\mathrm{receipts},t}-E_{\mathrm{payments},t},\quad Q_{\mathrm{hedge},t}=\lambda_tE_{\mathrm{net},t},\quad 0\le\lambda_t\le1
$$

各項先轉成同幣別與相容到期數量；$\lambda$ 是事前政策比例而非保證最適。模型暫不含超額避險，實際仍須評估數量不確定、現金時點與工具乘數。

## 手算與情境判讀

企業三個月後預計收外幣100、同日需付30，淨曝險70。若政策覆蓋80%，以56為工具基準，而非對100全部避險再忽略付款；收入變少時需按政策重新評估。

## 使用邊界與檢查

不能為了獲利預測放大工具超過合理曝險，也不能用會計分類取代經濟風險分析。交易對手、可用授信與補款要同時列入，不以公司名義自動假設資金無限。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/52.svg" target="_blank" rel="noopener"><img src="assets/figures/52.svg" alt="企業先自然抵銷再建立工具；預計收入有不確定性，工具數量應依事前政策調整。" loading="lazy"></a><figcaption>預計收入有不確定性，工具數量應依事前政策調整。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「企業先自然抵銷再建立工具」：找出哪部分已被營運付款抵銷。 再回答本單元問題：為何應先做自然抵銷再選工具？</p></div>

**練習：**為何應先做自然抵銷再選工具？

<details><summary>展開解析</summary>

可避免對已被營運收付款抵銷的部分再建衍生部位，減少不必要成本及新增曝險。

</details>

## 來源與適用範圍

[IFRS Foundation：IFRS 9 Financial Instruments](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/)。官方標準歷程與避險會計範圍；本課只教經濟與文件分工，不判定個別交易符合會計或當地法規。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
