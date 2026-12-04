# Banking：選讀離線實作

已實測CPython 3.15.2，只用標準函式庫，不需pip、金鑰、帳戶或網路。核心課程不需寫程式。

```powershell
python -m unittest discover -s . -p test_banking.py -v
python run_examples.py --list
python run_examples.py loan
python bankbench.py --output reports/new-run
```

20入口輸出JSON。案例輸出必須空目錄，保留原始`verification`；本機`reports`不進下載包。對照[驗證範圍](VERIFICATION.md)及[資料字典](DATA_DICTIONARY.md)。

核心是兩銀行及央行的原子交易、相對科目與資金限制；有放款、還本、利息、股利、跨行、提款、存現、央行借還、同業、急售、核銷和兩類QE及QT。壓力24案沒有實際機率、真實機構或歷史回測。

無庫存現金、完整家庭淨值、應計、稅費、期限、正式RWA分類、合格CET1、真實央行資格與法律處置。正權益的玩具融通條件不等於正式償付能力判定。模型不能用於真實付款或宣稱機構合規。
