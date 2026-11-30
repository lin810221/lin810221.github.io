# 同步FIFO的滿空邊界與同拍操作

資料順序、佔用量和是否接受請求必須共同驗證。

## 本課四深度模型

同一時脈、八位資料、深度四，空時head輸出零但不表示有可讀資料。令n為邊緣前佔用量：

$$take=pop\land(n>0),\quad put=push\land((n<4)\lor take),\quad n^{+}=n+put-take.$$

滿時若同拍有有效pop，仍可接受push，保持四筆；空時同拍push與pop只接受push，不立即穿透新資料，這是非fall-through規格。

## 指標與保存順序

讀寫指標分別在接受pop和push時前進，按深度環繞。不能只看兩個指標相等就區分滿空，還要有佔用量或額外環繞資訊。滿時同址讀寫要讓被彈出的仍是舊head，新的資料放到隊尾；記憶體碰撞行為因此也是設計的一部分。

## 實測與限制

隨附RTL由同步陣列實作，testbench用另一份順序佇列檢查一千零二十四個操作邊緣，包含滿、空、拒絕與同拍替換。它是單時脈FIFO，不提供雙時脈指標同步或非同步滿空保證，不能因資料結構名字相同就混用。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/36.svg" target="_blank" rel="noopener" aria-label="放大同步FIFO的滿空邊界與同拍操作圖解"><img src="assets/figures/36.svg" alt="同時推入與彈出不改佔用量；滿時若同拍彈出，仍可接受推入。" loading="lazy"></a><figcaption>FIFO以佔用量區分滿與空。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「同步FIFO的滿空邊界與同拍操作」讀圖：用讀寫指標和佔用量同時驗證資料順序，解釋空與滿的邊界策略。本節再檢查：FIFO已滿且同拍push與pop皆一，本課會接受幾個操作？佔用量如何變？</p></div>

**練習：**FIFO已滿且同拍push與pop皆一，本課會接受幾個操作？佔用量如何變？

<details><summary>展開解析</summary>

兩個都接受，舊head被彈出，新資料加入隊尾，佔用量保持四；空時則採另一個明訂策略。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py fifo`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
