# 選讀：公司理財計算器與ValuationBench

Python3.15.2，僅標準函式庫。先完整解壓，再在本資料夾執行：

```console
python -m unittest -q
python run_examples.py --list
python run_examples.py dcf
python valuationbench.py --output reports/replay
```

重算目的地必須尚未存在，程式不覆寫舊紀錄。52項測試、18入口；三家公司三情境五年，10CSV與摘要、雜湊。核心網站及學習單不需要Python。

假想無上限年末借款只是缺口補足，不是銀行承諾。稅下限零、無虧損抵用及遞延稅。FCFE現金勾稽已核對，不宣稱變動槓桿下固定Ke估值等價。完整限制見[驗證說明](VERIFICATION.md)及[資料字典](DATA_DICTIONARY.md)。
