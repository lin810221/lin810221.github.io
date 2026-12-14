# RiskBench 離線重跑

基準為 Python 3.15.3，使用標準函式庫。解壓後進入 `examples`。

```text
python -m unittest -v test_risk_models.py
python riskbench.py --output reports/reproduction
```

程式輸出輸入資料、逐日預測、壓力結果與摘要。用新或空目錄保存每次執行。可用 `--confidence 0.99` 比較另一個信心水準。完整欄位見[資料字典](DATA_DICTIONARY.md)。`verification` 保存本課使用的原始執行結果。不同平台浮點運算的最後數位可能有差異。

檢查每個模型是否有相同的 450 個日期、同日 VaR 和 ES 是否先於實現損失、超標是否群聚，以及改變目標日資料後同日預測是否仍相同。模型使用合成資料。信用損失、相關與壓力計算可在課程頁直接操作。
