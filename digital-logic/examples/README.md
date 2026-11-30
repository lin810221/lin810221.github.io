# 數位邏輯：參考模型、RTL與LogicBench

核心讀圖不需程式。本包含原創RTL、12個自我檢查testbench、45項Python參考測試、3個故意錯誤檢查，以及完整八位GCD專題。

## 先跑參考模型

安裝Python3.15.2，完整解壓並進入examples。Windows：

```powershell
py -3.15 -m venv .venv
.venv\Scripts\python.exe run_models.py --list
.venv\Scripts\python.exe run_models.py timing
.venv\Scripts\python.exe run_models.py gcd
.venv\Scripts\python.exe test_examples.py
```

macOS／Linux用 `python3.15 -m venv .venv` 與 `.venv/bin/python`。不需pip或API key。這些是Python參考模型，尚未執行HDL。

## 安裝正式Icarus13.0

[官方發布](https://github.com/steveicarus/iverilog/releases/tag/v13_0)與[安裝文件](https://steveicarus.github.io/iverilog/usage/installation.html)。Windows可在MSYS2的UCRT64終端執行 `pacman -S mingw-w64-ucrt-x86_64-iverilog`，再核對 `iverilog -V` 和 `vvp -V` 均為13.0。查核時官方MSYS2套件為1~13.0-2；未來套件若已變更，勿不核對就沿用舊驗證。正式GitHub release只有來源與手冊，不要求下載不明來源Windows安裝器。

Linux發行版套件可能仍是舊版；需要重現時可在獨立目錄由tag建置：

```sh
git clone --depth 1 --branch v13_0 https://github.com/steveicarus/iverilog.git iverilog-13-src
cd iverilog-13-src
sh autoconf.sh
./configure --prefix="$PWD/../iverilog-13"
make -j2
make install
```

依平台先安裝編譯工具、autoconf、gperf、flex、bison等官方文件列的建置需求。此流程安裝到指定目錄，不改成其他版本的開發分支。升級編譯器後重新編譯vvp輸入，勿混用不同版本位元碼。

## 真正執行HDL

```powershell
.venv\Scripts\python.exe verify_hdl.py --iverilog "C:\msys64\ucrt64\bin\iverilog.exe" --vvp "C:\msys64\ucrt64\bin\vvp.exe" --output reports/first
.venv\Scripts\python.exe verify_mutations.py --iverilog "C:\msys64\ucrt64\bin\iverilog.exe" --vvp "C:\msys64\ucrt64\bin\vvp.exe"
```

工具在PATH時可省略兩個路徑。runner不自動下載、不執行外部網表，只編譯隨附固定案例；每個程序有逾時。報告目錄必須不存在，避免覆寫證據。失敗會回傳非零狀態，不能只看最後印出的數字。

直接讀取單一案例的基本命令：

```sh
iverilog -g2012 -s tb_adder -o adder.vvp rtl/logic.sv tb/adder.sv
vvp adder.vvp
```

這是明列的SystemVerilog子集，不宣稱完整IEEE1800-2023功能皆受支援。`always_comb`、`always_ff`、四態、定寬和非阻塞更新都要依語意使用。hazard模組的人工延遲只用於模擬示範。

## 報告與排錯

`summary.json`列12案例與8697檢查、來源雜湊；`gcd-trace.csv`含六組輸入303筆邊緣後記錄；`gcd.vcd`是真正事件波形；`manifest.json`保存報告雜湊。CSV各欄定義見[資料字典](DATA_DICTIONARY.md)。

找不到RTL時確認完整解壓和所在目錄。工具版本不符先重新安裝或明確指定；有空白路徑加引號。Windows runner為子程序補入工具bin以便尋找DLL，工作檔只放自身.runtime。X失敗先查重設、驅動和觀察點，不用casex遮蔽。先看是否差一拍，再查舊值語意與有效條件。

本課未執行實體綜合、佈局繞線、STA、FPGA燒錄或類比亞穩態量測。[實際驗證](VERIFICATION.md)分開記錄所有層次。
