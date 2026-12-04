# 貨幣市場與短期利率報價

折價率、單利投資率及有效率有不同分母。

## 單利投資率

正價格 $P$、到期面額 $F$、年分數 $\alpha>0$，簡化持有到期單利投資率：

$$r=\frac{F/P-1}{\alpha}.$$

以98買100、期限半年，率約4.0816%。不是把價差2直接除面額100就得到相同年率，分母和期間都要核對。
## 折價報價

若以面額作分母的折價率 $d$，並按相應年分數報價：

$$P=F(1-d\alpha).$$

要求價格正。折價率4%、半年、面額100，價格98；它與前面的4.0816%投資率描述同筆現金但量尺不同。
## 短期也有風險

短期工具可能有信用、流動性、再投資及幣別風險，短年期不等於存款保障。商業票據、定存、國庫券和repo的權利、發行人及擔保不同，不能只比較最高數字。
## 文件和工具界線

實際票券日數、最低面額、費稅和交割需依市場條款。選讀程式包含ACT基礎與repo單利，沒有所有票券拍賣及報價格式引擎。研究先把不同率換到同付款現金及同幣別，再看信用和資金責任，不能靠「年化」一個字就當完全可比。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/28.svg" target="_blank" rel="noopener" aria-label="放大Repo：今天借與到期還"><img src="assets/figures/28.svg" alt="Repo：今天借與到期還。同一交易從出資人看是reverse repo；不含其他費用及複雜條款。" loading="lazy"></a><figcaption>同一交易從出資人看是reverse repo；不含其他費用及複雜條款。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「Repo：今天借與到期還」：指出融資利息和債券票息為何不同。再回答本單元問題：98買100、半年到期，單利投資年率約多少？</p></div>

**練習：**98買100、半年到期，單利投資年率約多少？

<details><summary>展開解析</summary>

4.0816%；同筆現金若以面額作分母折價報價是另一量尺。

</details>

## 來源與使用邊界

[TreasuryDirect：Pricing and Interest Rates](https://www.treasurydirect.gov/marketable-securities/understanding-pricing/)。以官方發行人資料核對票息與報價；課文及算例原創，沒有搬用美國稅制。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
