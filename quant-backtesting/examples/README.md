# ReplayBench 離線研究實作

已在 Python 3.15.3 實測。使用標準函式庫。解壓後進入 `examples`：

```text
python -m unittest -v test_backtest.py
python point_in_time.py
python replaybench.py --output reports/reproduction
```

用新或空目錄輸出，保留 `verification` 內的原始執行證據。資料、圖解和交易情境均為原創合成。點時查詢在 SQLite 記憶體資料庫執行；主回測從固定合成交易日讀入，與資料庫示例功能分開。

程式比較基準動能、無成本動能、低容量動能與等權。交易僅用下一個開盤拍賣，未成股數當場到期。先賣再買，同側按代號排序；只允許已有持股的賣出和有現金的買入。同日賣款可用、股息當日支付和拍賣供給模型均為簡化約定。

查 [資料字典](DATA_DICTIONARY.md) 了解各欄位和雜湊。下載包不需要網路、金鑰、訂閱或券商帳戶。
