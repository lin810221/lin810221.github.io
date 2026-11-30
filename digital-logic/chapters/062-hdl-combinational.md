# 組合程序要對所有輸入路徑賦值

用完整的組合描述避免無意保存歷史。

## 連續式與程序式

簡單AND、MUX可用 `assign`；較多分支可用 `always_comb`。純組合的目標是相同目前輸入得到相同輸出，不依先前分支。通常先給所有輸出預設值，再依條件覆寫，可降低遺漏路徑的風險。

```systemverilog
always_comb begin
  y = 4'b0000;
  case (op)
    2'd0: y = a & b;
    2'd1: y = a | b;
    default: y = 4'b0000;
  endcase
end
```

## 賦值與覆蓋

這種組合程序常用blocking `=`，讓程序中的中間計算依敘述相依立即可用。若某條路徑沒有賦值，輸出可能保留舊值，隱含鎖存器；`always_comb`的檢查不能替作者創造遺漏的規格。

## 一個訊號一份清楚責任

避免多個程序同時寫同一訊號；預設輸出應是規格合理值，不為消除警告隨便填零。若未知op應造成驗證失敗，可以在testbench另檢查，而不是用一份看似完整的default悄悄把錯誤輸入變成正常資料。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/37.svg" target="_blank" rel="noopener" aria-label="放大組合程序要對所有輸入路徑賦值圖解"><img src="assets/figures/37.svg" alt="完整選擇邏輯不保留歷史；遺漏賦值可能需要鎖存器保存上一個值。" loading="lazy"></a><figcaption>組合描述必須覆蓋每條路徑。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「組合程序要對所有輸入路徑賦值」讀圖：找出程式沒有賦值的分支，判斷輸出是否被迫保留舊值。本節再檢查：想寫組合MUX，卻只在sel為一時賦值，sel為零時可能推導什麼？</p></div>

**練習：**想寫組合MUX，卻只在sel為一時賦值，sel為零時可能推導什麼？

<details><summary>展開解析</summary>

可能需要鎖存器保存先前輸出，因為描述沒有定義另一條路徑的新值。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://steveicarus.github.io/iverilog/usage/getting_started.html)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
