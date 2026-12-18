## 先讀這張圖

![低優先持有 mutex 時，高優先需等候；中優先若搶占低優先會拉長等待。](assets/figures/rtos.svg)

**讀圖任務**　沿著低優先持鎖、高優先等待和中優先搶占的順序讀圖，指出哪個工作握有釋放鎖的能力。

## 通知、資料與共享資源

一筆樣本有內容可放 queue；僅需喚醒單一 task 可用 task notification；互斥共享匯流排可用 mutex。FreeRTOS 的 queue 一般複製 item；如果 item 是指標，複製的是指標而非內容，記憶體必須存活到接收者用完。ISR 採用對應的 FromISR API，遵從所用 port 的中斷優先序規則及喚醒回傳值，必要時請求切換。

## 優先序反轉

低優先 task 持有高優先 task 需要的 mutex。高優先被阻塞，若中優先長時間搶占低優先，釋放時間就拉長。支援優先權繼承的 mutex 可讓持鎖者暫時提高優先權，減少這類阻塞；仍應縮短持鎖、規定鎖順序並避免在持鎖時等待其他資源。

| 工具 | 可保存什麼 | 典型錯用 |
|---|---|---|
| queue | 固定大小的資料項目 | 指標指到已回收資料 |
| notification | 工作事件或計數 | 期待傳多筆任意長資料 |
| mutex | 資源所有權關係 | ISR 取得或等待 |

## 練習與解析

一個低優先日誌工作持匯流排鎖等待慢速裝置，高優先採樣因此錯過期限。可將匯流排統一交給服務 task，為每筆交易定期限與分段策略。調高優先序並不會縮短裝置本身的回應時間；先量鎖等待與總線占用，再辨認該縮短哪一段。

## 核對與出處

在學習筆記記下你採用的板型、時鐘或輸入假設，以及能用來驗證它的測試。圖解是本課原創簡化示意；實作時以該板的腳位圖、周邊規格及使用的 SDK 版本作為判斷依據。

[FreeRTOS 工作排程](https://html.freertos.org/Documentation/02-Kernel/02-Kernel-features/01-Tasks-and-co-routines/04-Task-scheduling/)、[FreeRTOS Kernel V11.3.3](https://github.com/FreeRTOS/FreeRTOS-Kernel/releases/tag/V11.3.3)。查核日期 2026-12-17。
