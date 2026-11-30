# 來源、版本與後續學習路線

把基礎知識的年代、工具版本與實際執行範圍分別保存。

## 基礎與工具

MIT Computation Structures的2017課綱用於校準數位抽象、組合、循序、FSM與資料路徑的基礎範圍；TI標準邏輯資料表說明為2016修訂，用於門檻、條件與規格判讀。兩者沒有因本課新增就變成2026新版。

## 當日查核

2026-11-30核對Icarus正式13.0、相配vvp與官方發布紀錄，MSYS2套件提供對應Windows實測環境。Python3.15.2為選讀工具。IEEE1800-2023是語言標準參考，不能將工具的部分SystemVerilog支援宣稱成完整實作所有2023功能。跨域原理另外核對原廠同步器與亞穩態資料。

## 實際完成範圍

本課有八十個單元、五十一張原創圖、獨立習題解析、參考模型、十二個真正HDL案例與完整GCD專題。事件模擬、人工危障延遲、手算setup／hold各自標明用途，未執行板上量測、佈局繞線或完整STA。

## 跨課閱讀

可回[電路學](../circuits/index.html)補電氣與動態觀念，或讀[電子學與類比電路](../analog-electronics/index.html)理解器件、門檻與訊號限制。完整Verilog／SystemVerilog與RTL、FPGA及CMOS VLSI是未來規劃，尚未完成的課不放失效閱讀連結。本課進度與筆記使用獨立儲存位置，不依其他課是否已讀決定能否開始。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/47.svg" target="_blank" rel="noopener" aria-label="放大來源、版本與後續學習路線圖解"><img src="assets/figures/47.svg" alt="8697次檢查來自不同測試範圍；全枚舉範圍與序列測試分開。" loading="lazy"></a><figcaption>12個真實HDL案例覆蓋不同機制。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「來源、版本與後續學習路線」讀圖：說明ALU全枚舉與GCD交易測試各自驗證哪些輸入空間。本節再檢查：為何資料表2016修訂、工具2026查核和本課發布日期應分別記錄？</p></div>

**練習：**為何資料表2016修訂、工具2026查核和本課發布日期應分別記錄？

<details><summary>展開解析</summary>

因為它們代表不同事實；查核或發布日期不會自動更新原始資料內容，也不會替舊的工具測試補上新版本證據。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://steveicarus.github.io/iverilog/releases/v13-0-release-note.html)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
