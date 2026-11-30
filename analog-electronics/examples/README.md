# 電子學與類比電路：計算、網表與AnalogBench

核心課程不需程式。本包含24個標準函式庫計算入口、49項測試、19個固定ngspice案例和完整AnalogBench。DT/QN/MN/QP是原創指定參數的教學模型，並非廠商料號模型。

## 從零開始

安裝Python3.15.2，完整解壓後進入 `examples`。Windows：

```powershell
py -3.15 -m venv .venv
.venv\Scripts\python.exe run_lab.py --list
.venv\Scripts\python.exe lab06.py
.venv\Scripts\python.exe test_examples.py
.venv\Scripts\python.exe project.py --output hand-first
```

macOS／Linux改用 `python3.15 -m venv .venv` 與 `.venv/bin/python`。不需pip、API key或雲端服務。最後一行只做手算近似，摘要明寫模擬未執行。

## 完整模擬

另從ngspice官方下載正式47，確認 `ngspice --version`，再依實際路徑執行：

```powershell
.venv\Scripts\python.exe spice_runner.py --ngspice C:\tools\ngspice\bin\ngspice.exe --report spice-report.json
.venv\Scripts\python.exe project.py --ngspice C:\tools\ngspice\bin\ngspice.exe --output analog-first
```

路徑有空白時加引號，也可對固定案例設定 `NGSPICE`。完整專題需明確給 `--ngspice`。本包不下載執行檔、不執行任意外部網表，只執行隨附已讀得懂的案例。每個子程序有逾時，工作檔限定自身 `.runtime`，忽略使用者 `.spiceinit`。

## 24個計算機制

前五個是二極體、動態電阻、LED與漣波；六到十是偏壓、β、共射極與跟隨器；十一到十六是MOS、Miller、耦合、差動與電流鏡；十七到二十三是運放、誤差、回授、濾波、噪聲、THD與功率；二十四是AnalogBench手算。

## AnalogBench輸出

輸出目錄必須新建，已存在就報錯，避免覆蓋舊證據。`summary.json`列DC、AC、兩振幅諧波及有限頻帶噪聲；`ac.csv`是來源到輸出複數增益，`small-transient.csv`／`large-transient.csv`為正弦輸入的暫態，`noise.csv`為輸出密度。`manifest.json`保存完整檔案雜湊。

小振幅5毫伏、大振幅200毫伏，均為1千赫茲峰值。DC供電9伏特，Rtop68k、Rbottom15k、RC3.3k，REa100與REb900歐姆、後者並100微法；來源1k，Cin1微法、Cout10微法、負載10k。QP有Early與接面電容，手算略掉這些效應，兩者預期略有差異。

## 排錯

找不到模組時確認完整解壓及所在目錄。SPICE `M` 是毫、`Meg`才是兆。BJT端點順序是集／基／射，MOS是汲／閘／源／體。AC1是形式小訊號導數，不是大振幅測試。雜訊先選 `noise1` 頻譜圖再輸出，不能從積分圖找密度。暫態FFT需重取均勻相干樣本。

[資料字典](DATA_DICTIONARY.md)與[驗證紀錄](VERIFICATION.md)列出單位、假設與未驗收範圍。
