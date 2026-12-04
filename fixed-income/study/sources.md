# 正式來源、版本與適用範圍

查核2026-12-04。所有圖文與教學數據原創；經典原理不包裝成當年新發明，正式2026參考頁亦不宣稱最新2027教材。海外稅及法律不移植台灣。

## TreasuryDirect：Pricing and Interest Rates

[TreasuryDirect：Pricing and Interest Rates](https://www.treasurydirect.gov/marketable-securities/understanding-pricing/)

以官方發行人資料核對票息與報價；課文及算例原創，沒有搬用美國稅制。

## TreasuryDirect：Marketable Securities Glossary

[TreasuryDirect：Marketable Securities Glossary](https://www.treasurydirect.gov/help-center/glossary-for-ms-td-accounts/)

權利、到期及應計利息的正式說明；實際條款仍以所持證券文件為準。

## ECB：Euro Area Yield Curves

[ECB：Euro Area Yield Curves](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_area_yield_curves/html/index.en.html)

官方零息、遠期及平價曲線資料；本課使用原創曲線，並未下載真實行情。

## ECB：Yield Curve Methodology

[ECB：Yield Curve Methodology](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_area_yield_curves/shared/pdf/technical_notes.pdf)

官方曲線方法；本課只實作明示逐步求解和logDF內插，沒有宣稱已估完整Svensson。

## Federal Reserve：Nominal Yield Curve

[Federal Reserve：Nominal Yield Curve](https://www.federalreserve.gov/data/nominal-yield-curve.htm)

區分估計曲線與原始可交易價格，不將更新後歷史版本當事前可得資料。

## CFA Institute：Curve-Based Risk Measures

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)

正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。

## SEC Investor.gov：Fixed Income Interest-Rate Risk

[SEC Investor.gov：Fixed Income Interest-Rate Risk](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-86)

監理投資教育資料；固定息票與固定價格並不相同。

## CFA Institute：Credit Default Swaps

[CFA Institute：Credit Default Swaps](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/credit-default-swaps)

正式2026公開參考頁；只介紹契約及受限信用模型，不宣稱完整CDS報價引擎。

## Federal Reserve：Proportionate Margining for Repo

[Federal Reserve：Proportionate Margining for Repo](https://www.federalreserve.gov/econres/notes/feds-notes/proportionate-margining-for-repo-transactions-20250214.html)

官方研究說明融資、擔保與haircut機制；本課不採其樣本統計作市場預測。

## New York Fed：SOFR

[New York Fed：SOFR](https://www.newyorkfed.org/markets/reference-rates/sofr)

美元有擔保隔夜基準，不是所有幣別或所有借款人的利率。

## New York Fed：Reference Rate Methodology

[New York Fed：Reference Rate Methodology](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates)

隔夜複利、指數與正式方法；教材簡例不取代假日、回看與付款延後條款。

## TreasuryDirect：TIPS

[TreasuryDirect：TIPS](https://www.treasurydirect.gov/marketable-securities/tips/)

本金隨通膨調整，到期保護原始面額；不保護二級市場溢價或提前賣出價格。

## Federal Reserve：TIPS and Inflation Compensation

[Federal Reserve：TIPS and Inflation Compensation](https://www.federalreserve.gov/data/tips-yield-curve-and-inflation-compensation.htm)

通膨補償不等於純通膨預測，曲線有方法及資料版本限制。

## CFA Institute：MBS Market Features

[CFA Institute：MBS Market Features](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/mortgage-backed-security-mbs-instrument-and-market-features)

提前還款及分券概念，本課未校準實際MBS提前還款模型。

## CME：Understanding SOFR Futures

[CME：Understanding SOFR Futures](https://www.cmegroup.com/education/articles-and-reports/understanding-sofr-futures)

區分SR1平均與SR3複利；本課只教報價機制，合約規格需當期核對。

## CME：Understanding Convexity Bias

[CME：Understanding Convexity Bias](https://www.cmegroup.com/education/courses/understanding-stir-futures/understanding-convexity-bias.html)

期貨與交換有付款及保證金時點差異；不是單靠100減價格就能完成交換曲線校準。

## CME：Treasury Futures Conversion Factors

[CME：Treasury Futures Conversion Factors](https://www.cmegroup.com/trading/interest-rates/us-treasury-futures-conversion-factor-lookup-tables.html)

轉換因子與交割籃子需查當期合約；沒有使用真實CTD或合約價格。

## 櫃買中心：債券制度簡介

[櫃買中心：債券制度簡介](https://www.tpex.org.tw/zh-tw/bond/service/introduction/tpex-bond.html)

官方頁的搜尋摘要可確認應計及外幣條款另訂；全文開啟受限，實際交割和稅務另核對正式文件。

## Python：Official Downloads

[Python：Official Downloads](https://www.python.org/downloads/)

2026-12-04查核最新穩定版3.15.2，選讀程式採標準函式庫並實際執行。

## 已執行及未實作

Python3.15.2標準函式庫，66項測試、20命令入口、36原創情境、10CSV。無實際市場資料或機率校準。瞬時曲線重估不含持有carry、違約、成本、融資、保證金及不確定責任；沒有完整日曆、OAS、CDS/MBS、利率樹或正式估值認證。台灣介紹全文開啟受限，引用只支持可見官方摘要，不代表全部制度已核對。
