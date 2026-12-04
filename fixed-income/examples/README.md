# 選讀計算器與BondBench

Python3.15.2，只用標準函式庫。完整解壓後在本資料夾執行：

```console
python -m unittest -q
python run_examples.py --list
python run_examples.py keyrates
python bondbench.py --output reports/replay
```

目的地必須尚未存在，程式不覆寫既有證據。66項測試、20入口；三曲線三策略四變化，36列重估及10CSV，附摘要與manifest。[驗證說明](VERIFICATION.md)、[資料字典](DATA_DICTIONARY.md)。

核心課程不需程式或帳戶。案例只做瞬時曲線重估，不含carry、費用、融資、信用、選擇權和不確定負債；不是歷史市場回測或正式交易估值。
