# 合成資料字典

全部為原創合成，金額為同一教學本位幣元，沒有真實公司、商品、帳戶或行情。率用每期小數，除另標百分比。

- returns：4路徑各24月，共96列，equity、bonds、cash是資產總報酬。
- ledger：12組共288列。月初流量、flow_fee、rebalance_fee、market_pnl、ongoing_fee與closing可核對；unmet不是已借款。net_return分母為opening加actual_flow，反映模型成本。
- holdings：每組每月三資產，共864列；value非負，正總財富時weight合計一。
- trades：再平衡買正賣負，共864列，包含零；不含比例流量金額，流量費在ledger獨立記錄。
- results：12組摘要，final_wealth、total_fees、rebalance_events、TWR、月MWR及單位化回撤。
- frontier：101個兩資產1%權重格點，可行曲線不全是效率點，不是一般連續求解器。
- bonds：21個年殖利率情境，年末票息4%、面額1000、5年，無違約及提前贖回。
- return_metrics：4組固定樣本，樣本標準差、IID年化、75%尾端及回撤。
- fx：9個本地資產與匯率情境，按累積因子連乘。
- attribution：兩組單期Brinson-Fachler分解，配置、選擇、交互合計2.6個百分點，不是因果估計。

早期與晚期衝擊資產報酬集合相同但順序相反。Bench決策先於當月報酬；本課沒有使用市場預測訊號。summary存範圍與來源雜湊；manifest只存其他11輸出，不包含自身。
