# 乾淨下載包重跑與驗證

用 CLI、雜湊和逐筆費用重建研究紀錄。

## 研究問題

解壓後從 `examples` 執行 `python -m unittest -v test_backtest.py`，再執行 `python point_in_time.py` 檢查晚到修訂。執行 `python replaybench.py --output reports/new-run` 產生六份 CSV、結果摘要及雜湊清單。新目錄可以避免不小心覆蓋原始執行。

## 定義與算例

先看 `summary.json` 的案例數、程式版本和行數，確認四條情境共有 320 筆每日資產。打開 `orders.csv` 任選正、負方向各一筆，用成交股數和成交價重做現金變化。依 `manifest.json` 的結果雜湊核對同一版本產出，再檢查整份 CSV 的小數或換行是否一致。

## 動手回放

本課以 Python 3.15.3 執行。CSV 和 JSON 固定使用 LF，原碼雜湊以 LF 正規化，避免 Windows 與 Linux 換行差異使內容識別失真。必要時比較指定欄位和可接受的浮點誤差，貨幣和股數的對帳應保持精確。

為目標版本建立空目錄並保留原 ZIP。逐筆比對 `manifest.json` 的原始雜湊，確認用相同標準函式庫版本。若跨平台小數最後位出現差異，先判定精確單位的股數與金額欄位是否仍相同，再看計算統計量的數值容許值。保留宣告種子、參數、資料和兩份輸出供重做。

本章的交付練習。交叉驗證資料行、候選列、委託列及資產淨值。所有時間索引均可查回交易日，每一筆現金事件可追到原始狀態。四條路徑必須使用共同資料設定；差異的解讀先以逐筆成交與實際部位為依據。

## 圖解與讀圖任務

<figure class="quant-figure"><a href="assets/figures/11.svg"><img src="assets/figures/11.svg" alt="相同合成區間內，基準動能及低容量路徑在退市附近下跌。" loading="lazy"></a><figcaption>低容量持現與暴露自成路徑；第四條無成本對照保存在案例面板。</figcaption></figure>

找出第86步附近的變化，再到公司行動表核對回收。 摘要相同但逐筆委託不同時，應判定已重現嗎？

<details><summary>展開解析</summary>

仍要查交易路徑。將數值對齊到事件索引與輸入版本，再確認差異來自環境、邏輯或只是一致的表達差。

</details>

## 參考來源

2026-12-08 發布，2026-12-14 查核並實際用官方 Windows 可攜版執行。核心用標準函式庫。 [閱讀 Python 3.15.3 官方發布](https://www.python.org/downloads/release/python-3153/)。

接著讀 [資料、策略、撮合與帳本介面](#034-architecture)。把可見資料與狀態變更放在可驗證邊界。
