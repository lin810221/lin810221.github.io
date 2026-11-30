# LFSR以線性回授生成有限的循環

最長週期和密碼安全是不同保證。

## 本課四位版本

狀態由右移與最低兩位XOR回授更新：

$$Q^{+}=\{Q_0\oplus Q_1,Q_3,Q_2,Q_1\}.$$

以非零種子一開始，會走遍十五個非零狀態再回到種子。若初始為全零，下一狀態仍是全零，形成吸收狀態，不能期待它自行離開。

## 抽頭約定很重要

不同資料可能用左移、右移、Fibonacci或Galois結構，並對多項式位元方向採不同標號。只抄「四階多項式」而不對照更新方程，容易接出不同週期。先用小位數手推完整狀態循環，再確認抽頭與種子排除條件。

## 用途與限制

LFSR可產生確定性的測試序列與某些擾碼序列，但它是線性、可預測且狀態有限的系統，不能當成安全金鑰亂數來源。十五狀態遍歷也不代表對任意組合電路自動完成所有輸入測試；有些輸入從未出現，包含全零。隨附參考模型檢查所有非零種子週期，HDL案例檢查enable與重設後的更新。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/23.svg" target="_blank" rel="noopener" aria-label="放大LFSR以線性回授生成有限的循環圖解"><img src="assets/figures/23.svg" alt="四個狀態位右移，最低兩位XOR後回最高位形成十五非零狀態。" loading="lazy"></a><figcaption>移位暫存器與LFSR回授。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「LFSR以線性回授生成有限的循環」讀圖：從0001手推下一個狀態，驗證十五次後回到種子。本節再檢查：為何這個XOR回授LFSR不能用全零當種子？</p></div>

**練習：**為何這個XOR回授LFSR不能用全零當種子？

<details><summary>展開解析</summary>

因為零右移仍是零，零XOR零仍是零，會永遠卡在全零狀態。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py lfsr`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
