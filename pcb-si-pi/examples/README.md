# 四層板離線範例

解壓後從包含 `examples` 資料夾的目錄執行。只需 Python 3.11 以上與標準函式庫。

```sh
python examples/board_report.py
python examples/board_report.py --pdn-csv > pdn.csv
python examples/board_report.py --browser-data
python -m unittest discover -s examples -v
```

- `interconnect.py` 計算無損線的入射波、有限次反射與接收端的直流終值，也用第一次 TDR 回波反算位置與阻抗。
- `pdn.py` 以複數計算串聯等效電阻、電感、電容及並聯支路的端點阻抗。
- `board_report.py` 組合固定工況。預設 JSON 含 8 組 SI、3 組 PDN 與 4 組 TDR。SI 的 `source` 和 `load` 欄位分別是發送端及接收端的事件序列，每個事件包含 ns 時刻及 V 電壓。JSON 的 `load_ohm` 為 `null` 時代表開路。
- 頻域 CSV 的每列有配置、Hz 頻率與 Ω 阻抗大小。掃描範圍是 10 kHz 到 100 MHz，100 kHz 到 20 MHz 的掃描點用於示範判定。
- `--browser-data` 輸出同一份資料的 JavaScript 版本，課程的互動實驗離線直接載入它。

建議先比較 180 mm 線路在開路負載下的兩種源阻，再從 CSV 找本地去耦與示範阻尼配置的頻帶最高點。傳輸線採理想步階與固定阻抗，供電採集中元件。示範波形用來練習推導和驗證流程，實板仍需確認器件模型、寄生、容差、控制迴路和量測參考平面。
