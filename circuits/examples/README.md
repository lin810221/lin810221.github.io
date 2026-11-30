# 電路學：選讀計算與CircuitBench

核心閱讀與互動不需Python。這個包以標準函式庫提供24個機制入口、可檢查的小型MNA、51項測試，以及14份可信固定ngspice網表。不要從公開網路取得不明網表後交給批次工具執行。

## 從零開始

安裝Python3.15.2，將ZIP完整解壓，進入 `examples`。Windows：

```powershell
py -3.15 -m venv .venv
.venv\Scripts\python.exe run_lab.py --list
.venv\Scripts\python.exe lab02.py
.venv\Scripts\python.exe test_examples.py
.venv\Scripts\python.exe project.py --output report-first
```

macOS／Linux改用 `python3.15 -m venv .venv` 和 `.venv/bin/python`。不需要pip安裝，沒有秘密設定或API key。命令中的反斜線是Windows路徑。`project.py` 不覆寫已存在目錄；重跑請使用新名稱。

## 選讀路線

入口名稱以 `run_lab.py --list` 為準。前十一個涵蓋功率、分壓、守恆、超節點、網目、四受控源、疊加、測試源、最大功率與三角星形；十二到十六是儲能與暫態；十七到二十三是RMS、相量、功率、頻率、極點、運放、變壓器與二埠；二十四串起專題。

## 獨立ngspice比較

另外安裝官方正式ngspice47，先確認 `ngspice --version`。本包不包含執行檔、安裝器或自動下載程式。

```powershell
.venv\Scripts\python.exe spice_compare.py --ngspice C:\tools\ngspice\bin\ngspice.exe --report spice-report.json
```

依實際路徑調整，有空白時加引號。也可設定 `NGSPICE` 為執行檔路徑。比較器只接受正式47，執行隨附固定網表，暫存於自己的 `.runtime` 後清除，每個子程序有逾時。輸出應為14個案例通過；不把平台上的路徑寫進公開驗證記錄。

## 模型契約

全部使用SI；DC來源為實數；AC採RMS相量與正時間指數；元件電壓第一端減第二端，電流第一端流向第二端。電流源箭頭同此方向；F/H控制電流需用V/E/H支路，必要時串零伏特感測源。DC電容開路、電感以零伏特約束處理。

`circuit_core.py` 不做時域積分、非線性、熱、噪聲、稀疏大系統或完整器件模型。`project.py` 的步階CSV是解析式取樣，AC則實際逐頻MNA；不得把解析取樣說成硬體測量。詳見[資料字典](DATA_DICTIONARY.md)與[驗證紀錄](VERIFICATION.md)。

## 排錯

找不到模組時確認整包解壓、從examples目錄執行。奇異矩陣先查浮接、矛盾理想源和控制支路。AC不可用零或負頻率，DC請省略頻率。SPICE `M` 是毫，`Meg` 才是兆。暫態先確認工作點與 `UIC` 的初值定義。
