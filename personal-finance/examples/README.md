# 選讀財務計算器與PlannerBench

核心閱讀不需程式。此處用Python3.15.2標準函式庫，無第三方套件、API、銀行連線或真實帳戶。完整解壓後進入examples：

```bash
python --version
python -m unittest discover -s . -p test_finance.py -v
python run_calculators.py --list
python run_calculators.py loan
python plannerbench.py --output reports/my-plan
```

輸出路徑必須不存在，避免覆寫舊證據。Windows可使用`py -3.15`；macOS或Linux可使用已安裝的`python3.15`。不需pip安裝。18個入口均使用固定教學案例，可編輯腳本另設假設，改動後重新執行測試與保留新輸出。

## 單位與重要邊界

單一幣別；案例為新臺幣，率輸入使用小數。compound和annuity的率是每期率；loan輸入年名目率並假設月率除十二；housing刻意採年攤還、同初始資金與同年度住房預算。所有付款時點見函式說明。

tax_net只計115與已公告116年度的淨所得一般級距，不認定所得、扣除、扶養、抵減、基本稅額或正式申報。borrowing_cost輸出月IRR、名目年化與有效年化，不冒稱法定總費用年百分率。deposit_cover要求輸入已確認符合保障範圍的一般存款，不能自行判定資格或正式賠付。

stress_cash負餘額是尚未籌資計畫，非自動授信；unfunded各期不能再直接相加當新借款。retirement先領後投資，資產不足則保存未滿足支出。浮點計算不是銀行契約取整引擎。

## 常見問題

- 找不到腳本：先完整解壓並進入examples，不在ZIP預覽內執行。
- 拒絕輸出：換一個不存在的新目錄，保留以前結果。
- 與銀行差幾元或更多：核對日數、費用、付款日、利率與取整；本模型不宣稱正式帳單相符。
- 出現缺口：檢查輸入與情境，保留失敗結果，不任意改成零。
- 年度不支援：重新查官方資料並明確更新原稿、模型、測試和輸出，不只換年份字樣。

資料欄位見[字典](DATA_DICTIONARY.md)，實測與限制見[驗證](VERIFICATION.md)。verification是原創合成封存，不是真實金融資料。
