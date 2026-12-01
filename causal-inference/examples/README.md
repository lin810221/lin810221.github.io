# CausalBench與因果方法小型核心

實測2026-12-01，Python3.15.2正式穩定版；只用標準函式庫，無網路、API、資料庫、GPU或第三方套件。完整解壓ZIP後進入`examples`：

```bash
python --version
python -m unittest discover -s . -p test_examples.py -v
python run_models.py --list
python run_models.py aipw
python causalbench.py --output reports/my-causalbench
```

輸出目錄必須不存在，程式拒絕覆寫舊分析。可自行換新路徑重跑。

18個入口：potential、dag、backdoor、frontdoor、randomization、regression、ipw、matching、aipw、did、staggered、rd、iv、longitudinal、mediation、sensitivity、transport、policy。

`causal_core.py`包含小DAG結構檢查、祖先moral graph d-separation、傳統後門、二元前門、權重、AIPW、QR回歸、2SLS點估計、局部線性RD、匹配及其他明列小型模型。程式拒絕非法機率和失去秩的設計，不靜默裁切或填補支持。

`causalbench.py`生成兩份2400位合成族群、四折nuisance與十列不同目標估計，另輸出DiD、交錯權重、RDD帶寬、IV排除反例與敏感度。原始`cohort.csv`含oracle以供模擬核對，估計器只取得可觀察欄位副本，沒有偷用未觀察結果。

80個核心測試核對解析答案、圖反例、支撐、符號、目標、權重、QR和資訊洩漏。教材與ZIP另有來源對應、雜湊和乾淨解壓檢查。這些驗證不等於真實研究的可交換性、平行趨勢或排除限制已成立。

詳見[資料字典](DATA_DICTIONARY.md)與[驗證紀錄](VERIFICATION.md)。
