# Pt100 電子量測離線範例

解壓後在包含 `examples/` 的目錄執行下列命令。程式只用 Python 標準函式庫。

```text
python examples/pt100_report.py --case nominal
python examples/pt100_report.py --case drift
python examples/pt100_report.py --case gaps --csv
python -m unittest discover -s examples -v
```

## 怎麼看輸出

- JSON 記錄兩點校準、三個留出參考、有效讀值數、缺點、擴展不確定度和品質結論。
- CSV 以高位在前的十六位元二補數保存原始碼。時間戳使用奈秒，序號對應排定的 20 個採樣時點。 `calibration_id` 指向本課的兩點校準，`flag` 區分正常與合成的超量程。
- 基準案例得到近 25 °C 的平均值。校準後漂移案例約 25.512 °C，獨立參考點超出示範區間。缺筆案例少序號 7，序號 13 超量程，平均只用 18 筆並標記待複驗。

## 模型與假設

Pt100 使用正溫區 Callendar–Van Dusen 近似，限 0–50 °C。使用 1 mA 激勵和理想 16 位元 ADC、正負 0.256 V 量程、每碼 7.8125 µV。合成前端有 1.0012 倍增益與 280 µV 偏移。漂移案例另加 200 µV。實板的共模、導線、自熱、干擾和實際 ADC 的轉換誤差須另外驗證。

合成擾動固定以便重跑，重複性公式及不確定度合成是教學示範。除由讀值散布計算的分量，校準與安裝分量分別假設為 0.08 和 0.06 °C，並假設相互獨立。擴展不確定度的涵蓋因子為 2。程式的 `within_demo_interval` 比較估值與已知參考的差距，對應教學重播的結果核對。

瀏覽器離線資料可用 `python examples/pt100_report.py --browser-data` 產生。 [TI RTD 量測指南](https://www.ti.com/lit/an/sbaa275a/sbaa275a.pdf) · [BIPM 計量指南](https://www.bipm.org/en/committees/jc/jcgm/publications)
