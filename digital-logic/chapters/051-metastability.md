# 跨時脈首先是取樣窗口與機率問題

一般數位事件模擬無法替代類比亞穩態解析。

## 問題從哪裡來

來源和目的時脈沒有受控相位關係時，資料變化可能靠近目的FF的取樣邊緣，違反setup或hold。FF可能在一段不確定時間內無法解析成正常邏輯值。這個物理狀態不是SystemVerilog中的某個特定X電壓，零延遲RTL也不會自行求出其持續時間。

## 常見的機率形式

某些器件以經驗模型描述平均故障間隔，例如

$$MTBF\propto\frac{e^{T_{res}/\tau}}{f_{clk}f_{event}}.$$

解析時間 $T_{res}$ 越長通常越好，時脈與事件活動越高通常越不利；$\tau$ 和比例常數必須來自器件資料和適用條件。沒有這些常數，不能從公式自行捏造多少年才會失敗。

## 架構比模擬巧合重要

兩級同步器主要給第一級更長解析時間，降低失敗傳播機率；仍需正確實體放置、鏈內時序和使用規則。若只跑幾段剛好沒撞到邊緣的波形，沒有看到錯誤並不是CDC安全證據。先分類單一level、脈衝或多位資料，再選相應協定。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/31.svg" target="_blank" rel="noopener" aria-label="放大跨時脈首先是取樣窗口與機率問題圖解"><img src="assets/figures/31.svg" alt="單一慢變控制訊號進入目的時脈的兩級正反器，第一級不應直接驅動功能邏輯。" loading="lazy"></a><figcaption>兩級同步器給第一級更多解析時間。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「跨時脈首先是取樣窗口與機率問題」讀圖：指出哪一級可能亞穩，以及多位資料為何不能逐位套用同樣推論。本節再檢查：若RTL模擬中的同步器輸出從未變X，能證明實體不會亞穩態嗎？</p></div>

**練習：**若RTL模擬中的同步器輸出從未變X，能證明實體不會亞穩態嗎？

<details><summary>展開解析</summary>

不能。一般零延遲數位模型不求解類比亞穩態，必須依架構、器件參數與實體條件評估。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://docs.altera.com/r/docs/683082/25.1/quartus-prime-pro-edition-user-guide/metastability-analysis-in-the-quartus-prime-software?contentId=3CBUkHSAI_WP06VDKqCqNQ)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
