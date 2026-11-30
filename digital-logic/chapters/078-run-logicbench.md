# 從安裝工具到真正跑完十二個案例

先執行版本檢查，再編譯與執行，最後核對自我檢查和匯出證據。

## 準備

完整解壓 `examples.zip`，依[程式說明](examples/README.md)安裝正式Icarus13.0和相配vvp。Windows可用MSYS2官方UCRT64套件，Linux可由正式tag建置；不要把不明來源安裝器當成本課必需。Python3.15.2用於選讀參考、批次驗證和報告，無第三方Python依賴。

## 編譯與執行

先看 `iverilog -V` 和 `vvp -V`，再在examples目錄執行：

```text
python verify_hdl.py --output reports/run-first
```

若工具不在PATH，可用 `--iverilog` 和 `--vvp` 明確指定路徑。有空白時加引號。工具只執行隨附的固定testbench，不自動下載編譯器，不要求雲端或FPGA板。

## 本次真正結果

12個HDL案例共8697次檢查通過。6組專題輸入的303筆邊緣後軌跡，逐拍符合獨立Python參考；完整VCD和CSV由實際vvp產生。數值紀錄與版本見[驗證文件](examples/VERIFICATION.md)，不是預先填好的假模擬輸出。

## 保留新證據

輸出資料夾必須不存在，避免覆蓋舊紀錄。失敗先讀案例和診斷，不要刪除checker或把未知直接改零來湊PASS。手算和Python模型可以先協助定位，但只有真正執行工具才可稱此次HDL重現完成。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/46.svg" target="_blank" rel="noopener" aria-label="放大從安裝工具到真正跑完十二個案例圖解"><img src="assets/figures/46.svg" alt="從Icarus13產生的邊緣後CSV讀取狀態、X、Y與結果有效。" loading="lazy"></a><figcaption>LogicBench真實模擬：48與18的狀態軌跡。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「從安裝工具到真正跑完十二個案例」讀圖：比較減法次數、有效結果出現的拍數與背壓保持時間。本節再檢查：只執行run_models.py gcd，能說本次已用Icarus執行專題嗎？</p></div>

**練習：**只執行run_models.py gcd，能說本次已用Icarus執行專題嗎？

<details><summary>展開解析</summary>

不能。那只是Python參考模型；真正HDL需編譯器與vvp執行verify_hdl.py或明列的直接命令。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py gcd`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://steveicarus.github.io/iverilog/releases/v13-0-release-note.html)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
