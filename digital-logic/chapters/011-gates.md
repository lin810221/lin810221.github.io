# 從真值表讀AND、OR、NOT與XOR

符號、運算式和全部輸入列必須表示同一個函數。

## 二值定義

每個輸入只取零或一。AND要求兩者皆一，OR只要至少一者為一，NOT反相，XOR則在兩者不同時為一。

$$A\oplus B=\overline{A}B+A\overline{B}.$$

本課布林式中的相鄰乘積代表AND，加號代表OR，上橫線代表NOT。XOR可以解釋成不保留進位的一位加法，但不等於完整的整數加法；兩個一的XOR為零，進位則需另一條輸出。

## 四態模擬的補充

HDL還可出現X與Z。零和未知作AND仍保證零，一和未知作OR仍保證一；其他組合可能未知。Z是高阻態，進入一般邏輯運算時通常按未知處理，不應視為自動補零。這些是模擬語意，不是類比電壓解析器。

## 位元與邏輯運算

在HDL，`&`、`|`、`^`通常逐位運算；`&&`與`||`做真假判斷。四位向量按位AND產生四位，邏輯AND通常產生一位。畫真值前先知道輸入是單一位還是向量，才能判斷語法是否對應原本想要的電路。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/07.svg" target="_blank" rel="noopener" aria-label="放大從真值表讀AND、OR、NOT與XOR圖解"><img src="assets/figures/07.svg" alt="AND、OR、XOR三個雙輸入閘及真值表。" loading="lazy"></a><figcaption>基本邏輯閘有符號也有真值。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「從真值表讀AND、OR、NOT與XOR」讀圖：由每一列輸入追輸出，並區分位元運算與邏輯判斷。本節再檢查：為何兩個一作XOR等於零，卻不能說一加一等於零？</p></div>

**練習：**為何兩個一作XOR等於零，卻不能說一加一等於零？

<details><summary>展開解析</summary>

XOR只表示和的最低一位；完整加法還有一個權重為二的進位位元，兩者合起來才表示二。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py gates`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
