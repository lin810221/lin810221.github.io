# 選讀：帳簿與計算器

核心閱讀不需程式。使用Python3.15.2，不需外部套件、金鑰、資料庫或網路。從此資料夾執行：

```text
python -m unittest discover -s . -p test_accounting.py -v
python run_examples.py --list
python run_examples.py cash
python ledgerlab.py --output reports/my-run
```

輸出資料夾必須尚未存在，避免覆蓋。18個入口：equation、journal、trial、closing、prepaid、statements、cash、revenue、allowance、inventory、nrv、depreciation、impairment、debt、lease、dupont、cycle、elimination。各入口回傳JSON。

LedgerLab產生10CSV、summary.json及manifest.json。兩個虛構年度期間，非真實公司；分錄內部以分保存，報表金額為元。直接法與使用淨應收之間接法核對；不把信用損失重複加回。稅率20%、固定備抵率及分類均為明示假設。完整企業所得稅、遞延稅、OCI、租賃與合併沒有整合進兩期帳簿；個別計算入口另有簡化模型。

驗證紀錄見VERIFICATION.md；每次執行結果可與verification封存比較。來源雜湊正規化換行為LF，輸出雜湊使用原始位元組。
