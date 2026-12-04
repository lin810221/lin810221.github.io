# 國際金融：選讀離線計算與FxBench

實測CPython 3.15.2，標準函式庫，不需pip、金鑰、帳戶或網路。核心閱讀不需寫程式。

```powershell
python -m unittest -v test_fx.py
python run_examples.py all
python run_examples.py delivery
python fxbench.py --output reports/new-run
```

20個入口輸出JSON。案例輸出需新或空目錄；請保留原始verification。測試在reports下保留獨立生成證據，reports與.runtime不進下載包。

[驗證範圍](VERIFICATION.md)、[資料字典](DATA_DICTIONARY.md)。報價方向固定本幣／外幣；各式複利明示。36案事前策略、468筆帳、15筆資金敏感度，沒有機率、下單、真實CSA或個別投資建議。

期初不足不開工具；期間遠期補款不足立即平倉，未付留應付款。固定本金額度的利息只增加債務，不產生新現金；期末支付順序是明示教學假設。不要將淨現金結算結果當實物交割備款證明。
