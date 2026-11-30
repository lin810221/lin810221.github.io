# 自我檢查testbench要有獨立的預期值

讓錯誤造成明確失敗，比只把數字印出來更有驗證價值。

## 三個部分

刺激提供輸入，oracle依規格求預期輸出，checker在明確時間比對實際值。輸入應包含邊界、一般情境與非法條件策略；隨機刺激不等於自動正確，也不保證所有重要轉移都被覆蓋。

## 小空間可全枚舉

兩個四位運算元與八種操作共有

$$N=2^4\times2^4\times8=2048$$

種ALU二值組合。這可以完整窮舉，並對結果及旗標逐一檢查；但四態輸入、跨拍協定和實體時序是其他空間，不能一併宣稱已覆蓋。

## 不要抄同一份錯誤

RTL用位元式求加法溢位，oracle可用整數解碼後判斷結果是否超出有號範圍。GCD的RTL用反覆減法，參考用取餘數法。不同方法不能保證完全無錯，卻能減少相同拼寫錯誤在兩邊互相認可。

## 成敗要可重現

發生不一致就用 `$fatal` 讓程序失敗，輸出案例與輸入；保留固定刺激和版本。只畫波形或列印「看起來差不多」的結果，不足以形成自動驗收。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大自我檢查testbench要有獨立的預期值圖解"><img src="assets/figures/40.svg" alt="刺激送入DUT，也送入規格參考；比對器在適當觀察點檢查差異。" loading="lazy"></a><figcaption>自我檢查testbench有獨立的預期值。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「自我檢查testbench要有獨立的預期值」讀圖：指出此規格需要哪個獨立oracle，以及何時觀察輸出才能避免競態。本節再檢查：只在testbench印出y，完全沒有預期值比較，能稱為自我檢查嗎？</p></div>

**練習：**只在testbench印出y，完全沒有預期值比較，能稱為自我檢查嗎？

<details><summary>展開解析</summary>

不能。它提供觀察資料，卻沒有根據規格判定成敗；需要明確oracle與checker。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://steveicarus.github.io/iverilog/usage/getting_started.html)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
