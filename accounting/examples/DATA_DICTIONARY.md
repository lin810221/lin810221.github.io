# 合成帳簿輸出字典

所有period為虛構年度1或2，不是實際日期；金額TWD元。journal的debit及credit是正金額，cash_class為O、I、F或空白；balances正常以借餘正、貸餘負保存，statements已轉成可讀報表金額。

- statements：兩期損益、資產負債權益、現金及三類流量；balance_residual須零。
- bridge：淨利至CFO各項調整，淨應收含備抵，避免重複加回信用損失。
- trial：每期結帳前各科目借貸餘額；與journal可重算。
- journal：44筆交易與結帳的108列借貸明細，ID唯一於分錄層。
- cash：只有真實現金淨變動的22筆明細，分類依本例政策。
- inventory：全部進貨可用後賣120件的FIFO和期間加權平均，非移動平均。
- depreciation：期初年0至年5帳面，年0費用零、其餘48000。
- ratios：第二期正平均資產權益的杜邦因子及ROE。
- scenarios：base、slow_collections各兩期，慢收連動期末備抵。
- allocation：相對售價800及400分攤交易價1000，未表示已履約。

summary：實測環境、模型邊界、來源雜湊與主結果；manifest：除自身以外11份輸出原始位元組雜湊。不包含實際公司、個資或即時財報。
