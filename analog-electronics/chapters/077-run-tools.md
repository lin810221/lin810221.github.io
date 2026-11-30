# 從零執行：Python、ngspice與可信網表

核心計算零第三方依賴，完整非線性模擬需另外安裝正式ngspice47。

## 安裝與最短路線

網頁閱讀不需安裝。若要重現程式，安裝查核日正式Python3.15.2，完整解壓程式包後進入 `examples`，Windows可執行：

```powershell
py -3.15 -m venv .venv
.venv\Scripts\python.exe run_lab.py --list
.venv\Scripts\python.exe test_examples.py
.venv\Scripts\python.exe project.py --output hand-first
```

macOS／Linux使用 `python3.15` 和 `.venv/bin/python`，核心沒有pip套件或API key。

## 真正模擬

從ngspice官方下載正式47，確認版本，再依安裝位置調整：

```powershell
.venv\Scripts\python.exe spice_runner.py --ngspice C:\tools\ngspice\bin\ngspice.exe --report spice-report.json
.venv\Scripts\python.exe project.py --ngspice C:\tools\ngspice\bin\ngspice.exe --output analog-first
```

有空白的路徑加引號。工具不自動下載執行檔，只批次執行隨附、可讀的固定網表；每個子程序有逾時，暫存限制在自己的執行目錄。

## 常見命令細節

SPICE `M` 是毫、`Meg` 才是兆；暫態 `SIN` 是峰值。雜訊命令會建立頻譜與積分圖，本包明確 `setplot noise1` 後輸出密度，避免從錯的當前圖讀不到 `onoise_spectrum`。報告目錄必須新建，不覆寫舊結果。

## 讀圖與條件檢查

<figure class="ae-figure"><a href="assets/figures/47.svg" target="_blank" rel="noopener" aria-label="放大從零執行：Python、ngspice與可信網表圖解"><img src="assets/figures/47.svg" alt="ngspice47對原創QP教學模型求得頻率響應，含耦合、旁路與接面電容。" loading="lazy"></a><figcaption>AnalogBench實際掃頻：通帶與高頻衰減。端點、箭頭與參數依圖示，非比例。</figcaption></figure>

<div class="ae-task"><strong>讀圖任務</strong><p>「從零執行：Python、ngspice與可信網表」讀圖：指出哪些元件支配低頻、高頻，並與忽略寄生的中頻手算比較。再按本節條件回答：不提供ngspice路徑而只跑專題，會得到什麼？</p></div>

## 自我檢查與解析

先標電壓極性、電流方向、工作區和單位，再計算。將近似假設寫在式子旁，保留未四捨五入值到最後。

**問題：**不提供ngspice路徑而只跑專題，會得到什麼？

<details><summary>展開解析</summary>

只得到明列的手算近似，摘要會寫模擬未執行；不會悄悄下載工具或偽造SPICE資料。

</details>

## 來源與模型界線

[本節對應教材或原廠文件](https://ngspice.sourceforge.io/docs/ngspice-47-manual.pdf)。查核2026-11-30；基礎教材出版日、資料表修訂日與工具發布日分開記錄。ngspice47與Python3.15.2是本課實測工具基準，不宣稱舊教材有2026新版。

圖、文字和算例為原創整理。程式中的DT、QN、MN、QP等為明列參數的教學模型，不是原廠1N4148、2N3904或2N7002合格模型。器件規格要依廠牌、封裝、測試條件和工作範圍另外判讀；本課未作實體硬體量測。
