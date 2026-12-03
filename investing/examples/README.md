# 選讀計算器與PortfolioBench

使用Python3.15.2，只用標準函式庫，無網路、金鑰、資料庫或行情下載需求。核心閱讀不用程式。在解壓後的examples目錄執行：

```text
python -m unittest discover -s . -p test_investment.py -v
python run_examples.py --list
python run_examples.py two-asset
python portfoliobench.py --output reports/my-run
```

輸出資料夾必須尚未存在，避免覆蓋。18入口涵蓋future、present、real、total-return、geometric、risk、tail、drawdown、bond、gordon、two-asset、minimum、capm、currency、fees、rebalance、sharpe、mwr。

完整程式產生10CSV、summary.json、manifest.json，三規則四條合成24月路徑。起始百萬、前12期初投入1萬、後12期初要求取1.5萬；流量按目前持有比例且計費，之後依已知持有判斷再平衡，再施加當月總報酬與資產費。沒有借款，提款不足另外保留。

交易率0.1%、年資產費0.4%是假設；可分割持有、無稅、無委託簿及真實交割。沒有真實市場樣本外證據、個人推薦或正式績效認證。IRR只在一次換號且搜索範圍可夾根時回值。來源雜湊正規化LF，輸出雜湊以原始位元組。
