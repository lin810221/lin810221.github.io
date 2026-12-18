## 先讀這張圖

![CPU 經由匯流排存取 SRAM、外部 Flash 與周邊，DMA 可獨立搬移資料。](assets/figures/architecture.svg)

**讀圖任務**　從持久映像找到 SRAM 的方向，說明哪個重設步驟完成後才可讀取準備好的全域變數。

## 啟動鏈

RP2040 重設後先進 Boot ROM。正常從外部 Flash 啟動時，早期引導碼設定存取外部 Flash 的方式；後續啟動程式設定堆疊與例外向量，複製有初值的資料到 SRAM、清零未初始化區段，最後進入 C 程式。BOOTSEL 是另一條載入路徑。Cortex-M 向量表開頭放初始堆疊指標與重設處理器入口，其他項目由例外或中斷編號索引。

## 用證據定位停在哪裡

有 SWD 時先以載入的 ELF 核對程式計數器符號及 map 位址。若 main 以前就停止，查 reset、時鐘與連結佈局；main 已到達而 LED 不亮，就檢查板型、腳位複用和輸出方向。最後測獨立從 Flash 冷啟動，避免把 debugger 放到 SRAM 的映像誤當成可持久開機程式。

| 區段 | 初始來源 | 執行時落點 |
|---|---|---|
| .text | 韌體映像 | 通常主要在 Flash 映射視窗 |
| .data | 韌體映像內的初值 | SRAM |
| .bss | 啟動碼清零 | SRAM |
| stack | 初始堆疊指標、函式呼叫 | SRAM |

## 練習與解析

在 main 第一行設斷點，檢查有初值的全域變數、零初始化的全域變數和自動區域變數。前兩者遵從靜態儲存期初始化規則；區域變數需先賦值再讀。調整 SRAM 連結配置後，先用 map 確認堆疊不會踩入資料區。

## 核對與出處

在學習筆記記下你採用的板型、時鐘或輸入假設，以及能用來驗證它的測試。圖解是本課原創簡化示意；實作時以該板的腳位圖、周邊規格及使用的 SDK 版本作為判斷依據。

[RP2040 Datasheet，Release 13](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)、[Raspberry Pi Pico 板型與腳位文件](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)。查核日期 2026-12-17。
