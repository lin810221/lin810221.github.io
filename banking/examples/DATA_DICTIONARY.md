# BankBench資料字典

同一任意教學貨幣，非台幣或美元真實數列。`step`是事件序號，不是月或日；信用比例與折減採小數。

|檔案|列數|內容|
|---|---:|---|
|events.csv|12|12基準事件及系統變動|
|bank_sheets.csv|26|初始與12後續、兩銀行共26筆表|
|central_bank.csv|13|13央行相對科目|
|consolidation.csv|13|13商業銀行部門合併與同業抵銷|
|indicators.csv|26|26玩具權益與RWA、放存等比率|
|policy_ops.csv|6|六種央行買賣及借還的獨立對照|
|stress_results.csv|24|24條件壓力案摘要|
|stress_ledger.csv|61|61筆壓力事件及總量變動|
|money_aggregates.csv|13|13基數、教學廣義量及觀察乘數|
|fire_sales.csv|9|九組資產出售帳面、現金及損失|

## 銀行表與央行

`reserves`是銀行在央行資產，`securities`與`loans`為明示帳面單位，`interbank_asset`為對另一銀行債權。負債`deposits`、`wholesale`、`cb_borrow`、`interbank_borrow`分開，`equity`可負；`pledged`為證券已占用部分，不是額外資產。`assets`及`liabilities`各為相應加總，`residual`是資產減負債減權益。

央行`other_assets`初始230不變，`securities`與`loans`隨操作更新，`reserves_liability`等於銀行準備金合計，`currency`等於本課公眾現金。無銀行庫存現金、其他央行負債或央行權益模型。

## 事件與貨幣量

`event`為事件種類，`amount`依事件代表本金、帳面資產量或付款，`bank`為主要銀行，`other`為相對銀行。`price`為每帳面1的出售價格，`haircut`為擔保折減，不是利率。`delta_base`、`delta_broad`、`delta_reserves`、`delta_deposits`及`delta_equity`是該事件全系統相應變化，不是獨立交易。

`base`為公眾現金加銀行準備金，`broad`為公眾現金加模型存款；後者不是正式M2。`observed_multiplier`只是兩者比值，不是固定放款機器。`gross_assets`、`gross_liabilities`為銀行加總，`interbank_elimination`是部門內抵銷額，`external_assets`及`external_liabilities`抵銷後仍應與合計權益平衡。

## 指標與壓力

`rwa`採放款1、證券與同業資產0.2、準備金0的玩具權重；`equity_rwa`不是合格CET1比率，`equity_assets`不是正式監理槓桿比率。`loan_deposit`只描述存量比，`unencumbered`是證券減已占用額，不代表正式HQLA。

`case`識別信用比例、提款比例與政策。`loss_rate`乘初始放款得到`credit_loss`，`run_rate`乘初始存款得到`requested`。`paid`為真正支付現金，`unmet`保留未付請求；`remaining_deposits`只扣已付，不刪未付。`sale_book`、`sale_proceeds`及`fire_sale_loss`分別為出售帳面、收到現金與損失。`new_cb_borrow`僅新取得借款，非初始已有借款。

`equity`保留負值，`insolvent`僅表示負帳面權益，`nonpositive_equity`另含零；兩者都不是正式法律判定。`liquidity_met`僅指本窗口提款已滿足，不能證明機構可合法正常營業。`remaining_reserves`、`pledged`及`identity_residual`保存資金、擔保及核帳資訊。

壓力前先施加信用損失，再用固定政策。央行融通只在正帳面權益、未占用擔保足夠時提供，折減10%；急售價格0.8且買方B準備金及存款須足。沒有任意透支、未確認融資或重複占用；無市場價格回饋、正式資格與法律處置。所有24案都沒有發生機率。
