# Derivatives：選讀離線程式

實測Python 3.15.2，只用標準函式庫，不需pip、網路、金鑰或真實帳戶。主課不需寫程式。

```powershell
python -m unittest discover -s . -p test_derivatives.py -v
python run_examples.py --list
python run_examples.py bsm
python hedgebench.py --output reports/new-run
```

20入口各輸出JSON。案例要求空目錄，保留舊證據；`verification`是已執行原始結果，`reports`是本機新輸出且不進下載包。對照[驗證紀錄](VERIFICATION.md)及[資料字典](DATA_DICTIONARY.md)。

包含BSM、解析Greeks、歐式IV、CRR歐式及美式、配對Monte Carlo、離散ES、交換和簡化CVA。HedgeBench為一張賣方買權加股票與現金，12月觀察、無股利、常數模型波動、同率無限假設借貸。獨立期貨追繳示範不足即平倉，與整合避險帳簿分開。

所有價格路徑、曲面與損失樣本原創合成；沒有歷史行情、實際機率、回測績效或報酬保證。未含奇異商品、完整XVA、正式監理資本、實際清算保證金與交易執行。
