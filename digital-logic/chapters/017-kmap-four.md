# 四變數卡諾圖要看環繞與重疊

四角可合成一組，對角卻不能因距離近就合併。

## 兩軸都採Gray

AB作列、CD作欄，順序均為 `00`、`01`、`11`、`10`。邊界左右環繞、上下環繞，所以四角互為矩形分組的相鄰成員。每組格數為一、二、四、八或十六，不可任意三格一組。

$$F(A,B,C,D)=\sum m(0,2,8,10)=\overline B\,\overline D.$$

四個對應碼字的B和D固定為零，A與C可變，因此保留兩個反相literal。

## 核對反例

化簡後必須回查所有十六列，而不只檢查被圈起的一。若誤把四角當成整張圖的四個大區塊，就可能覆蓋原本為零的中間列。完整窮舉對這種小函數非常便宜，適合當作畫圖後的第二道檢查。

## 最小與唯一

某些函數有不只一份相同成本的最小覆蓋；可選不同重疊組得到等價結果。說明答案時要寫成本準則，例如先最少積項、再最少literal。本課選讀模型只對最多四變數做精確小問題搜尋，不冒稱可直接處理任意大型邏輯最佳化。

## 讀圖與自我檢查

<figure class="dl-figure"><a href="assets/figures/11.svg" target="_blank" rel="noopener" aria-label="放大四變數卡諾圖要看環繞與重疊圖解"><img src="assets/figures/11.svg" alt="AB與CD皆採00、01、11、10，四角一組對應B與D均為零。" loading="lazy"></a><figcaption>四變數卡諾圖：四角也是相鄰。圖為機制簡化，端點和時間依圖說，非比例。</figcaption></figure>

<div class="dl-task"><strong>讀圖任務</strong><p>「四變數卡諾圖要看環繞與重疊」讀圖：指出四角共同不變的位元，寫出化簡項並回查全部真值。本節再檢查：四角分組中為何A與C被消去，而B與D留下？</p></div>

**練習：**四角分組中為何A與C被消去，而B與D留下？

<details><summary>展開解析</summary>

因為四角涵蓋A與C的兩種值，B和D則在每格都為零；不變的兩個條件才需要保留。

</details>

## 選讀：參考模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py kmap`。這是獨立Python參考模型；真正HDL模擬用 `verify_hdl.py`，兩者在[LogicBench驗證](#078-run-logicbench)逐拍對照。核心讀圖與習題不要求寫程式。

## 來源與驗證界線

[本節對應的基礎教材或工具文件](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)；查核2026-11-30。基礎課綱、文件修訂與工具發布分別記錄，不把MIT2017教材或TI2016文件稱為2026新版。

本課文字、電路、圖與算例為原創整理。Icarus Verilog13.0與vvp13.0實際執行隨附12個案例；只使用明列的SystemVerilog子集。邏輯功能、人工延遲示範、手算時序、實體STA與硬體量測分開，數位事件模擬不預測類比亞穩態。
