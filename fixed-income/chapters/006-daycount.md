# 日數慣例與付款日曆

相同利率乘不同年分數，利息可能不同。

## 實際日數的兩個例子

若起訖間實際天數為 $d\geq0$，$\text{ACT/360}$與$\text{ACT/365F}$的年分數分別為：

$$\alpha_{360}=\frac d{360},\qquad\alpha_{365F}=\frac d{365}.$$

同樣30天，分別約0.083333與0.082192。本金100、單利4%，利息為本金乘年率乘相應年分數；分別約0.3333及0.3288。
## 不是所有慣例都除365

$\text{Actual/Actual}$有不同定義，$\text{30/360}$也有月底及閏年調整版本。週末、假日、營業日調整、付款延後和起訖是否包含都影響結果。不能見到「實際天數」就假設分母365，也不能將所有國家或證券通用化。
## 計息日和付款日

計息區間界定利息屬哪段時間，付款日是現金交付時點，重設日又可能更早。估值折現要用實際支付日期，利息金額則依契約計息。觀察期與支付期不一致時，需分欄，避免把所有日期壓成一個到期日。
## 已實作的邊界

選讀程式實作日期差的$\text{ACT/360}$及$\text{ACT/365F}$，核對閏日；沒有營業日曆、除息期、短長首尾期或所有$\text{Actual/Actual}$版本。台灣與外幣國際債應另核對正式條款，工具能算兩種慣例不代表正式交割系統已完成。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/05.svg" target="_blank" rel="noopener" aria-label="放大30天，不同日數基礎"><img src="assets/figures/05.svg" alt="30天，不同日數基礎。固定單利4%，實際30天；不包含所有日曆及其他實際日數慣例。" loading="lazy"></a><figcaption>固定單利4%，實際30天；不包含所有日曆及其他實際日數慣例。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「30天，不同日數基礎」：重算兩根柱，指出分母差異。再回答本單元問題：同30天、相同本金年率，$\text{ACT/360}$與$\text{ACT/365F}$利息完全相同嗎？</p></div>

**練習：**同30天、相同本金年率，$\text{ACT/360}$與$\text{ACT/365F}$利息完全相同嗎？

<details><summary>展開解析</summary>

不同，年分數分母不同；依正式契約選用，不能挑有利者。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py daycount`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[TreasuryDirect：Pricing and Interest Rates](https://www.treasurydirect.gov/marketable-securities/understanding-pricing/)。以官方發行人資料核對票息與報價；課文及算例原創，沒有搬用美國稅制。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
