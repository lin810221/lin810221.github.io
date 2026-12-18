## 先讀這張圖

![旋鈕進 ADC，按鍵生成標記；排程和佇列分別累計跳期與丟棄。](assets/figures/project.svg)

**讀圖任務**　從旋鈕輸入沿採樣、排程、佇列與 UART 走到主機，標記按鍵事件和丟失計數在哪裡合流。

## 旋鈕資料記錄器規格

每 100 毫秒取得一筆 ADC，按鍵經 20 毫秒去彈跳後標記一筆；輸出 CSV，使用以開機為起點的裝置毫秒。保留排定採樣的跳期數與佇列滿時的丟棄數，序號可追查缺口。輸出繁忙時保留已排隊的舊資料，丟棄最新；按鍵標記若還沒入佇列，在下一筆成功記錄時帶出。

| 欄位 | 意義 | 驗收 |
|---|---|---|
| seq | 採樣序號，跳期也佔序號 | 遺失時可見缺口 |
| time_ms | 實際擷取時的裝置毫秒 | 與主機接收時間分開 |
| adc | 0 到 4095 的原始碼 | 旋鈕從低轉到高 |
| marked | 去抖後的新按壓 | 同次長按只出一筆 |
| skipped、dropped | 累積排程跳期、丟最新 | 能區分來不及採樣或輸出欠速 |

## 從無板到板上

先重播無板案例，查事件數、時間戳、序號與欄位。板端先跑 blink，再切成 logger。隨接線表逐一接 GP15 按鍵、GP26 電位器和 GP0 UART；保留共同接地。先讀原始資料，確認滿量程不代表真實伏特，電壓轉換和校準記在上位機。

## 練習與解析

一筆資料 seq 為 8、下一筆為 11。對照 skipped 和 dropped 累加差；若跳期多兩次是主程式晚到，若丟失多兩次是佇列滿。兩種一起發生時分別處理，避免只加大佇列而忽略排程超期。

## 核對與出處

在學習筆記記下你採用的板型、時鐘或輸入假設，以及能用來驗證它的測試。圖解是本課原創簡化示意；實作時以該板的腳位圖、周邊規格及使用的 SDK 版本作為判斷依據。

[Raspberry Pi Pico 板型與腳位文件](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)、[Pico C/C++ SDK 2.3.1 版本紀錄](https://github.com/raspberrypi/pico-sdk/releases/tag/2.3.1)、[RP2040 Datasheet，Release 13](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)。查核日期 2026-12-17。
