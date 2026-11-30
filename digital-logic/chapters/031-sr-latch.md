# SR鎖存器以回授建立兩種穩定狀態

先指定NOR或NAND實作，才能正確說明有效電位與禁用輸入。

## NOR型的操作

本節為高有效S、R的NOR型SR鎖存器。S單獨為一時置位，R單獨為一時重設；兩者皆零時保留先前狀態。兩個閘互相回授，讓某個輸出不再只由目前外部輸入決定。

$$Q=\overline{R+\overline Q},\qquad \overline Q=\overline{S+Q}.$$

這是穩定關係式，不能當成兩個完全同步、瞬間完成的軟體賦值。初始條件、閘延遲與外部脈衝都影響如何到達穩定狀態。

## 禁用條件

S與R皆為一會把兩輸出同時壓成零，因此不再互補；同時釋放時最後狀態不可保證。這不是多一個可安全使用的正常資料狀態。NOR型和低有效NAND型的保持與禁用組合不同，課堂表格必須把極性寫在標題中。

## 實際用途與限制

SR回授可解釋記憶的起點，但一般同步設計更常使用有清楚取樣邊緣與規格的正反器。外部接點彈跳、過窄脈衝與非法釋放不能只靠布林穩定方程解決。若模擬一開始得到X，也可能表示尚未建立可確定的初始狀態，而非模擬器壞掉。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/19.svg" target="_blank" rel="noopener" aria-label="放大SR鎖存器以回授建立兩種穩定狀態圖解"><img src="assets/figures/19.svg" alt="兩個交叉耦合NOR，S與R同為一是禁用的儲存條件。" loading="lazy"></a><figcaption>NOR型SR鎖存器靠回授保存狀態。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「SR鎖存器以回授建立兩種穩定狀態」讀圖：按NOR真值追S或R單獨為一，分辨置位、重設與保持。本節再檢查：NOR型SR在S與R皆為一時，為何不能把兩輸出仍當成互補？</p></div>

**練習：**NOR型SR在S與R皆為一時，為何不能把兩輸出仍當成互補？

<details><summary>展開解析</summary>

因為兩個NOR輸出都被壓成零；互補關係已失效，同時釋放後的最終狀態也不保證。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
