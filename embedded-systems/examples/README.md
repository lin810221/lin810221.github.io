# 嵌入式系統與微控制器範例

下載並解壓 `examples.zip`。在包含 `examples` 資料夾的目錄執行以下指令。

## 不接開發板

重播只需 Python 標準函式庫，已用 Python 3.15.3 執行測試。使用固定輸入測試按鍵彈跳、採樣延遲、佇列滿載與傳輸恢復。

```text
python -m unittest discover -s examples -v
python examples/run_logger.py
```

輸出應含 12 筆樣本。第一筆帶按鍵標記，末筆的 `skipped` 為 1、`dropped` 為 2。程式以毫秒假時鐘重播，`ready` 是模型提供的傳輸可用訊號。板上的 UART 使用 FIFO 並逐字元發送，另有一筆正在送出的訊息。

## 建置原版 Raspberry Pi Pico 韌體

選用原版 Pico（RP2040）。先依 [Raspberry Pi C/C++ SDK 設定指南](https://www.raspberrypi.com/documentation/microcontrollers/c_sdk.html)準備 Arm GNU 工具鏈、CMake、Ninja 和 picotool。Pico W 與 Pico 2 的板型與腳位配置需要另外核對。

```powershell
git clone --branch 2.3.1 --depth 1 --recurse-submodules https://github.com/raspberrypi/pico-sdk.git
$env:PICO_SDK_PATH = (Resolve-Path ./pico-sdk).Path
cmake -S examples/firmware -B build-pico -G Ninja -DPICO_BOARD=pico
cmake --build build-pico
```

若 CMake 找不到 picotool，可以先從[Raspberry Pi SDK 工具發行頁](https://github.com/raspberrypi/pico-sdk-tools/releases/tag/v2.3.1-0)取得相對應的主機版本，並在配置時加上 `-Dpicotool_DIR=<含 picotoolConfig.cmake 的資料夾>`。之後可使用同一份已配置的工具鏈與 SDK 離線建置。

若 Windows 連結器在含中文字元的路徑找不到 GCC 或 C 標準函式庫，將範例、SDK、交叉工具鏈和建置目錄放到英數路徑，例如 `C:\pico-dev`，再以全新的 build 目錄配置。

建置產物中的 `embedded_blink.uf2` 用於板載 LED 初驗，亮、暗各 250 毫秒。`embedded_logger.uf2` 採樣 ADC 每 100 毫秒一次，GP15 按鍵會改變板載 LED，並標記下一筆成功入列的樣本。若多次按下發生在同一筆資料成功入列前，會合成一個標記。

## 接線與燒錄流程

接線前拔下 USB。核對[原版 Pico 的板型及腳位圖](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)。以下用的是 GP 編號，括號內為實體腳位。

| 元件 | 連接 |
|---|---|
| 按鍵 | GP15（20）接按鍵，另一端接 GND |
| 10 kΩ 電位器 | 兩端接 3V3(OUT)（36）與 AGND（33）；游標接 GP26（31） |
| 串列轉接器 | GP0（1）接 RX，兩側 GND 相連；使用支援 3.3 V 邏輯的轉接器 |

Pico 以 USB 供電，轉接器的電源腳留空。連上串列終端，選 115200 鮑、8N1、無流量控制。按住 BOOTSEL 再接上 Pico 的 USB，將單一 UF2 複製到出現的磁碟；先驗閃燈，完成後再燒錄記錄器。串列終端若在開機後才開啟，可能錯過表頭。

```csv
seq,time_ms,adc,marked,skipped,dropped
```

以 `time_ms` 當裝置擷取時間、`seq` 找缺口。主機程式接收慢時，普通 UART 並不會通知 Pico。因此「壅塞後佇列滿」在無板模型中用虛擬接收者驗證，板上輸出與線路時序須另量測。請在真實裝置驗收時記錄板型、韌體版本及接線。
