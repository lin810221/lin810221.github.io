# 嵌入式系統與微控制器學習包

解壓後，`assets/figures/` 含 12 張原創圖解。這份學習包搭配課程內的 36 個單元使用，做完主線後可用[專題驗收學習單](acceptance.md)複習。

## 建議順序

1. 先理解板型、重設及位址空間，瀏覽 C 暫存器單元，畫出 GPIO 到應用的路徑。
2. 操作去彈跳、採樣期限和理想 ADC。將預期時間、代碼及原始輸入記在學習單。
3. 學 UART、SPI、I²C 及緩衝後，跑專題重播並查看跳期和丟失如何分開記帳。
4. 有原版 Pico 時，進行交叉編譯、閃燈、接線與串列記錄。最後延伸 RTOS、同步、功耗與復原。

## 官方資料基準

- Pico C/C++ SDK 2.3.1 用於原版 Pico 韌體，板型為 `pico`。[Raspberry Pi Pico SDK 2.3.1](https://github.com/raspberrypi/pico-sdk/releases/tag/2.3.1)
- 晶片與周邊依據 RP2040 Datasheet Release 13，文件建置日為 2026-11-19。[RP2040 Datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)
- FreeRTOS Kernel V11.3.3 為排程與同步章的基準。[FreeRTOS Kernel V11.3.3](https://github.com/FreeRTOS/FreeRTOS-Kernel/releases/tag/V11.3.3)
- I²C 交易使用 UM10204 的一般模式概念。[NXP I²C-bus specification and user manual](https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/other/19118/1/UM10204.pdf)

官方資料查核日期為 2026-12-17。核心練習使用假時鐘和可重播資料。真實腳位電壓、UART 位元時序、ADC 誤差、耗電及 Watchdog 復原需實機量測。
