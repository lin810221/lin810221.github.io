## 先讀這張圖

![旋鈕進 ADC，按鍵生成標記；排程和佇列分別累計跳期與丟棄。](assets/figures/project.svg)

**讀圖任務**　讀圖時在每層標出會發生的等待，解釋為何串列滿時應暫緩輸出但仍保留真實採樣時間。

## 依序跑三件事

主迴圈先讀原始按鍵並更新去抖狀態，接著看採樣期限；若很晚才被呼叫，跨過的期限計為跳期，只取當下的新 ADC 值。最後讓 UART FIFO 能接受多少位元組就寫多少，保存字串送到的索引。主迴圈尚有其他工作可做，送字元不應在 FIFO 滿時長期佔住整個迴圈。

~~~text
python examples/run_logger.py
python -m unittest discover -s examples -v
~~~

## 看壅塞與跳期的不同

無板範例安排一段會阻礙輸出的情境，佇列填滿後累計 dropped；另安排重播時鐘跳躍，累計 skipped。兩者都可能令 seq 有缺口，量測欄位可以判別。測得輸出頻寬有餘也要測最壞突發：串列管線若真的不處理，多數 UART 不會知道 host 應用落後；在 mock 直接讓送出函式忙碌，可重現佇列滿行為。

## 練習與解析

在 100、200 毫秒已採樣後，主迴圈卡到 550 毫秒才再跑。期限 300、400、500 都已到，跳過前兩個，當下取一筆對應 500 的序號，下一期限 600。不要立即補讀三次再寫回過去的時間戳；那會製造看似等間距、實際同時量到的假資料。

至課程總覽操作無板實驗。也可下載[範例包](examples.zip)，以固定的時間戳和輸入重播案例，將結果與本單元的預期值比對。

### 重播程式

<!-- example:run_logger.py -->

## 核對與出處

在學習筆記記下你採用的板型、時鐘或輸入假設，以及能用來驗證它的測試。圖解是本課原創簡化示意；實作時以該板的腳位圖、周邊規格及使用的 SDK 版本作為判斷依據。

[Raspberry Pi Pico 板型與腳位文件](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)、[Pico C/C++ SDK 2.3.1 版本紀錄](https://github.com/raspberrypi/pico-sdk/releases/tag/2.3.1)、[RP2040 Datasheet，Release 13](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)。查核日期 2026-12-17。
