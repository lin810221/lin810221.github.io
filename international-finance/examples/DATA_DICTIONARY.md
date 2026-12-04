# FxBench資料字典

全為原創合成。D為本幣，F為外幣；spot與strike均本幣／外幣，資金與淨值以本幣計，receipts及hedge以外幣計。

|檔案|列數|內容|
|---|---:|---|
|quotes.csv|4|正向、倒數與交叉雙邊報價|
|parity.csv|24|三本幣率、四期限及兩複利的平價|
|basis.csv|5|五種明定本幣腿基差及回推|
|forward_values.csv|15|五即期、三剩餘期的空外幣舊約市值|
|options.csv|10|五即期及兩類歐式模型保費|
|deliveries.csv|12|三實收、四即期的實物交割淨額與總額備款|
|scenarios.csv|36|36案期末狀態和完整負債摘要|
|ledger.csv|468|36案各13筆的逐月資金帳|
|funding.csv|15|五種本金額度、三事前策略|
|macro_scenarios.csv|9|九組通膨條件的PPP和雙邊實質指數|

## 一致方向和模型

parity中mode為simple或continuous，rd/rf皆年率小數、years為直接給定年分數。basis明定加本幣單利分子腿，不代表通用市場基差符號。options為每外幣本金本幣保費，sigma年化小數；case則使用連續率。

deliveries獨立示範實物遠期，gross_prefunding為外幣實收不足時需補買的總額本幣，不等於淨損益。FxBench本身是本幣現金結算，沒有把實物總額融資問題冒充已處理。

## 事前輸入

spot起點30，rd/rf連續率3%/1%，sigma20%，hedge100外幣。賣遠期鎖價是無摩擦連續平價減每外幣0.08；賣權履約30、模型保費加每外幣0.03。即期半價差0.05，現金按本幣率、擔保2%、貸款5%、未付平倉款8%累積。本金額度固定500，敏感度另外五種。所有利率與價格均假設。

路徑是對數起終點加正弦波形，十二個月末；末期直接設指定終點。沒有機率。期初工具成本不足則not_opened，之後保留未避險業務；非自動取得額外融資。

## 摘要

case為穩定案例識別，policy為unhedged/forward/put。end_spot、receipts、line為情境條件；expected_receipts始終100。hedge是計畫本金，not_opened時並未建立工具，須連status判讀。closed_step只記期間補款不足的關閉月；空值表示沒有這項事件。

initial_cost是初始模型市值對成交的價差，非總保費。total_unfunded合計未滿足初始開倉成本或擔保需求，不能再直接當損失扣一次。total_exit_cost為平倉反向賣價相對中間模型價值的額外成本。net_interest為現金和擔保利息減貸款及應付款利息。

cash為期末自由現金，loan_debt含本金利息，trade_payable為仍欠平倉或工具款，net_value為現金減兩負債，可負；terminal_unpaid是貸款與其他應付款合計。max_identity_residual為逐月調節最大絕對殘差，非模型外部準確度。

## 逐月帳

step為0至12，0期初，years是步數除12。active為工具是否仍存在；status是事件後狀態。cash、collateral、loan_principal、loan_debt、trade_payable分別為自由現金、已貼現金、本金、含息貸款及未付其他款；不能把loan_debt增額全部當新借現金。

derivative_mark為事件結束後模型市值，關閉或到期為零。net_value是自由現金加擔保加市值減兩負債。business_cash為期末實收外幣按買價售出；derivative_cash_due為到期工具帶符號應收付，derivative_cash_paid只記真實收付的帶符號額，不能以應付代替實付。

margin_call為本月要求增加擔保，margin_posted為實際貼出，unfunded_call為未滿足。collateral_released為真的退回額；new_cash_draw為新提本金，loan_repayment包括實付利息和本金。net_interest為當期淨利息，close_exit_cost為本月平倉價差。terminal_obligations_due在末期列開始支付前所有義務；關閉月也可記應付平倉款，須連step閱讀。identity_residual為實際財富變化減利息、結算前重估、業務款及退出成本的調節差。

## 支付與限制

貸款先付應計利息再還本金。本金上限只限制新現金支用，含息總債務可以超過上限。期間遠期補款不足立即平倉，全部擔保釋放來結清，不足部分保留應付且計息；後續不重開。期末先釋放擔保、收業務款及工具正付款，依工具應付、舊應付、貸款順序清償。此時序與順位只是明示教學假設，不是真實CSA、法律、信用或日內PvP模型。對手正付款均如期收到，沒有CVA。
