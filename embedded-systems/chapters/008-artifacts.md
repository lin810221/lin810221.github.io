## 先讀這張圖

![ARM 工具鏈連結 ELF，工具轉成 UF2，BOOTSEL 載入；SWD 對照 ELF 符號。](assets/figures/tools.svg)

**讀圖任務**　找出圖中的 ELF 和 UF2 分支，交代哪個供符號除錯，哪個能在開發板進入 BOOTSEL 時載入。

## 同一份韌體的不同檔案

編譯器將翻譯單元變成目標檔，連結器依腳本安排位址、解析符號、擇取需要的庫。ELF 包含區段和符號；map 顯示物件與區段放在哪裡；UF2 是開發板支援的載入格式。保存 CMake 工程、來源與測試命令，方便對照映像如何生成。

~~~text
arm-none-eabi-size build-pico/embedded_logger.elf
arm-none-eabi-nm --print-size --size-sort build-pico/embedded_logger.elf
arm-none-eabi-objdump -h build-pico/embedded_logger.elf
~~~

## 用配置證明容量

Flash 報表常含指令、唯讀資料與需要拷貝的初值；SRAM 預算還要看初始化資料、零區、堆疊和動態配置。ELF 檔案大小包括除錯資訊。增添 512 個 16 位元元素的靜態緩衝，元素共占 1024 位元組；最後區段預算還要包含對齊以及其他符號。

## 練習與解析

Debug ELF 比 Release 大三倍，先比同板型產物的可載入區段和 map，再看 UF2 的傳輸區塊開銷。若差異主要來自除錯區段，兩種檔案大小的倍數就不相等。寫一頁產物對照記錄，為每次測試標記工具版本和 build 類型，避免拿兩份不同的映像交叉比較。

## 核對與出處

在學習筆記記下你採用的板型、時鐘或輸入假設，以及能用來驗證它的測試。圖解是本課原創簡化示意；實作時以該板的腳位圖、周邊規格及使用的 SDK 版本作為判斷依據。

[Raspberry Pi C/C++ SDK 設定指南](https://www.raspberrypi.com/documentation/microcontrollers/c_sdk.html)、[Pico C/C++ SDK 2.3.1 版本紀錄](https://github.com/raspberrypi/pico-sdk/releases/tag/2.3.1)、[Arm GNU 工具鏈安裝手冊](https://learn.arm.com/install-guides/gcc/arm-gnu)。查核日期 2026-12-17。
