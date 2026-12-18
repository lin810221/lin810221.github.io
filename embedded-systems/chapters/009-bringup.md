## 先讀這張圖

![ARM 工具鏈連結 ELF，工具轉成 UF2，BOOTSEL 載入；SWD 對照 ELF 符號。](assets/figures/tools.svg)

**讀圖任務**　沿圖上的載入與回報方向畫一條測試路徑，標記如何判定重設以後已真正進入主程式。

## 最小啟動順序

先以原版 Pico、可傳資料的 USB 線測板載 LED。按住 BOOTSEL 再連接 USB，出現 RPI-RP2 磁碟後複製 UF2。載入後磁碟卸載並重新啟動。接外部按鍵、ADC 與串列時先拔掉 USB。實體腳位號與 GP 號不同，應以該板腳位表比對。使用相容的三點三伏特邏輯與共地。

## 量測優先順序

| 現象 | 先查 | 如何確認 |
|---|---|---|
| 看不到 USB 磁碟 | 線材、供電、BOOTSEL | 換已知可用的線 |
| 燒錄後無輸出 | 板型、腳位、重設 | 對照 ELF 與冷啟動 |
| UART 無文字 | 共地、資料方向、鮑率 | 分析儀先驗 TX |
| 時序偶發錯誤 | ISR、輸出與排程 | 打點並擷取時間窗 |

SWD 可以停住 CPU、看暫存器與記憶體。停止時周邊可能仍在動；檢查除錯凍結設定，再做不中斷執行的量測。保存版本、板型、供電與工具設定，將問題變成可重現事件。

## 練習與解析

串列埠全是亂碼，分別核對共地、位準、TX 到 RX、鮑率、框格式。一次改一項，保留改前改後波形。如果 TX 腳自身就沒有跳變，優先查複用設定和程式有沒有執行到送出呼叫，再查接收端。

## 核對與出處

在學習筆記記下你採用的板型、時鐘或輸入假設，以及能用來驗證它的測試。圖解是本課原創簡化示意；實作時以該板的腳位圖、周邊規格及使用的 SDK 版本作為判斷依據。

[Raspberry Pi C/C++ SDK 設定指南](https://www.raspberrypi.com/documentation/microcontrollers/c_sdk.html)、[Pico C/C++ SDK 2.3.1 版本紀錄](https://github.com/raspberrypi/pico-sdk/releases/tag/2.3.1)、[Arm GNU 工具鏈安裝手冊](https://learn.arm.com/install-guides/gcc/arm-gnu)。查核日期 2026-12-17。
