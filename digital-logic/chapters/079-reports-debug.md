# 用摘要、逐拍CSV與反例檢查專題結果

結果正確只是起點，還要確認中間動作與介面保持。

## 四種輸出

`summary.json`列案例檢查數、來源SHA256和驗證範圍；`gcd-trace.csv`列六組輸入的邊緣後控制與資料；`gcd.vcd`提供完整事件波形；`manifest.json`保存報告檔案雜湊。雜湊確認檔案一致性，不代表內容的邏輯正確性。

## 讀四十八與十八

先看reset，再看載入邊緣；RUN中的X、Y依序變成三十／十八、十二／十八、十二／六、六／六，下一次判斷後進HOLD，result為六。後續受阻期間仍有效，直到out_ready邊緣才回IDLE。以相同的邊緣後定義對照，不能只因表格列號相差一就任意補等待。

## 反例與除錯

零輸入卡住常是終止判斷遺漏；最大比例輸入逾時可能是界限或更新錯；結果受阻時valid消失是交易保持錯；只有符號端點錯則應回位寬和有號規則。依失敗類型縮小案例，比把所有現象都歸因時脈更有效。

## 可重現驗證

離線包應完整保留原稿、testbench和說明。重新解壓到乾淨目錄跑同樣案例，確認不是依賴作者暫存檔。若改原稿，應生成新報告和雜湊；舊的八千六百九十七檢查紀錄不能自動當成新版已驗收。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/47.svg" target="_blank" rel="noopener" aria-label="放大用摘要、逐拍CSV與反例檢查專題結果圖解"><img src="assets/figures/47.svg" alt="8697次檢查來自不同測試範圍；全枚舉範圍與序列測試分開。" loading="lazy"></a><figcaption>12個真實HDL案例覆蓋不同機制。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「用摘要、逐拍CSV與反例檢查專題結果」讀圖：說明ALU全枚舉與GCD交易測試各自驗證哪些輸入空間。本節再檢查：報告的SHA256都一致，是否就代表FSM功能已證明正確？</p></div>

**練習：**報告的SHA256都一致，是否就代表FSM功能已證明正確？

<details><summary>展開解析</summary>

不代表。雜湊支持檔案一致性；功能仍需依規格、oracle、checker與實際測試範圍判斷。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://steveicarus.github.io/iverilog/usage/getting_started.html)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
