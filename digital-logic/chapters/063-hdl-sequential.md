# 循序程序以非阻塞賦值表達同拍舊值

右值取樣與左值更新分開，才能正確描述同步暫存器。

## 基本模式

```systemverilog
always_ff @(posedge clk) begin
  if (rst) begin
    q1 <= 1'b0;
    q2 <= 1'b0;
  end else begin
    q1 <= d;
    q2 <= q1;
  end
end
```

本次邊緣先依舊值計算右側，再安排非阻塞更新，因此q2得到舊q1。改用blocking並依敘述順序寫，可能讓模擬中的q2讀到剛改完的值，和預期的兩級同步儲存不同。

## 不要把語法口訣當全部

組合用blocking、FF用nonblocking是清楚的初學規則，但真正重要的是事件、右值取樣和單一寫入責任。若在兩個正緣程序混用賦值方式並依賴執行先後，容易形成競態；調整原稿順序不是可靠修復。

## testbench觀察點

正緣剛發生就立即讀q，可能仍在非阻塞更新前。本課測試用固定的驅動階段和邊緣後觀察間隔，讓結果可重現；這個模擬觀察延遲不是聲稱器件clock-to-Q恰為一奈秒，必須與實體時間分開解讀。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/38.svg" target="_blank" rel="noopener" aria-label="放大循序程序以非阻塞賦值表達同拍舊值圖解"><img src="assets/figures/38.svg" alt="兩級暫存器在同一有效邊緣更新，第二級得到第一級的舊值。" loading="lazy"></a><figcaption>非阻塞賦值讓同拍暫存器讀舊值。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「循序程序以非阻塞賦值表達同拍舊值」讀圖：在某一邊緣同時寫下兩級的右值，再更新左值。本節再檢查：此程式在正緣前q1為零、d為一，本次更新後q2是多少？</p></div>

**練習：**此程式在正緣前q1為零、d為一，本次更新後q2是多少？

<details><summary>展開解析</summary>

q2為零，因為它取樣舊q1；q1則更新為一。

</details>

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://steveicarus.github.io/iverilog/usage/getting_started.html)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
