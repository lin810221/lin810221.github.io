# 時脈週期主要改setup，不能拿來修hold

先知道哪個限制失敗，再選擇修正路徑的方式。

## 最小週期

在單一路徑模型中，setup邊界可改寫為

$$T_{min}=t_{cq,max}+t_{comb,max}+t_{setup}+U-s,\qquad f_{max}=\frac1{T_{min}}.$$

前節算例得到最小週期七點九奈秒，對應約一百二十六點六MHz。這只是該條路徑的setup界限，而且還有負的hold餘裕，因此不能宣稱整個設計已可在這個頻率安全運作。

## hold沒有週期項

將週期從十增加到二十奈秒，setup餘裕增加十奈秒，hold仍為負零點一奈秒。修hold通常要在適當位置增加最小資料路徑延遲或調整時脈關係，並重新檢查setup。不能隨便在RTL加延遲語法就認為工具會做出可控的實體delay cell。

## 管線也不是萬用修復

把長組合路徑切成多級可改善每級最大延遲，但新增FF和很短的級間路徑可能帶來hold、時脈負載與延遲成本。結果必須逐級分析，也要確認原本每筆資料的時序和valid對齊沒有被改壞。頻率、單筆延遲與吞吐要分開報告。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/27.svg" target="_blank" rel="noopener" aria-label="放大時脈週期主要改setup，不能拿來修hold圖解"><img src="assets/figures/27.svg" alt="相同最短延遲，兩個週期的setup餘裕不同，hold餘裕不隨週期改變。" loading="lazy"></a><figcaption>降低時脈不會修好hold。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「時脈週期主要改setup，不能拿來修hold」讀圖：說明哪個參數能改hold餘裕，以及修短路徑可能帶來的取捨。本節再檢查：前節算例將週期加倍後，負的hold餘裕是否自動消失？</p></div>

**練習：**前節算例將週期加倍後，負的hold餘裕是否自動消失？

<details><summary>展開解析</summary>

不會。此模型的hold式沒有週期T，仍須處理最短資料路徑或時脈關係。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py timing`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
