# PackageBench與選讀模型

核心閱讀不需要程式。選讀以2026-12-01官方最新穩定CPython3.15.2實測，只用標準函式庫，預設離線，不控制任何儀器。

完整解壓後，在examples資料夾執行：

```bash
python test_examples.py
python run_models.py --list
python run_models.py thermal
python packagebench.py --output reports/my-run
```

輸出路徑必須不存在。14個CLI入口涵蓋互連、熱、熱機械尺度、設限、分布、加速、零失效、guard與產能；不是14個獨立製造實驗。

PackageBench真正解雙節點熱方程、對右設限資料做Weibull MLE與KM、掃描人工量測的guard。資料原創且明列為合成，沒有實體封裝、ATE、量測壽命、完整標準資格或已驗證現場外推。

[欄位與單位](DATA_DICTIONARY.md) · [實際驗證](VERIFICATION.md)
