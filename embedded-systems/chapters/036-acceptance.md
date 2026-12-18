## 先讀這張圖

![旋鈕進 ADC，按鍵生成標記；排程和佇列分別累計跳期與丟棄。](assets/figures/project.svg)

**讀圖任務**　對照專題圖與驗收表，為每段資料流指定一種證據，最後指出只能由實際板子解答的兩個問題。

## 由小到大的驗收表

| 目標 | 無板驗證 | 實機驗證 |
|---|---|---|
| 去彈跳 | 固定 trace 的閾值與次數 | 量到實際按鍵波形 |
| 取樣 | 期限推移、跳期與資料碼範圍 | 量採樣時間與參考雜訊 |
| 傳輸 | 佇列滿、恢復及字元次序 | 查 UART 波形與 host 擷取 |
| 開機 | 檢查建置產物與入口配置 | 冷啟動、斷電及重插 |

## 移植步驟

移到 STM32、ESP32 或 Pico 2 時，保留資料契約、時間規格、去抖邏輯和測試案例。換 GPIO、ADC、UART、clock 的轉接層，重查腳位容許電壓、時間單位、輸出路徑與記憶體。不同晶片的中斷控制、原子指令與 DMA 行為可能不同，每一項都要回到版號對應的手冊核對。

## 練習與解析

如果模型測試全部通過，板子的樣本仍漂移，先讓輸入接已知穩定電壓排除感測來源，再查參考電壓、通道切換時間和地；最後比對軟體採樣週期。測試地圖中的「沒有接過實機」要明列，模型通過與真的燒錄、測電壓是不同的證據。保留執行命令、裝置配置和重播資料以供下次移植。

### 跨課閱讀

[數位邏輯與邏輯設計](../digital-logic/index.html)補充位元、FSM 與時序。[訊號與系統](../signals-systems/index.html)補充採樣與混疊。[電路學](../circuits/index.html)補充電源、電位與量測模型。

## 核對與出處

在學習筆記記下你採用的板型、時鐘或輸入假設，以及能用來驗證它的測試。圖解是本課原創簡化示意；實作時以該板的腳位圖、周邊規格及使用的 SDK 版本作為判斷依據。

[Raspberry Pi Pico 板型與腳位文件](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)、[Pico C/C++ SDK 2.3.1 版本紀錄](https://github.com/raspberrypi/pico-sdk/releases/tag/2.3.1)、[RP2040 Datasheet，Release 13](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)。查核日期 2026-12-17。
