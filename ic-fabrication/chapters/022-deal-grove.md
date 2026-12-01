# Deal–Grove成長式與線性拋物區

氧化層越厚，氧化物種穿越它的阻力通常越明顯。

## 先分反應與擴散限制

$$
x^2+Ax=B(t+\tau),\qquad \frac{dx}{dt}=\frac{B}{2x+A}.
$$

$x$是厚度，$A$是長度尺度，$B$是面積每時間常數，$\tau$處理初始氧化層。薄層近似線性速率$B/A$，厚層逐漸呈平方根時間關係。模型依平面、擴散和反應假設，超薄初始氧化可能需要修正。

## 有初始氧化層的穩定計算

$$
x^2+Ax=x_0^2+Ax_0+Bt.
$$

教學取$B/A=0.01\,\mathrm{nm/s}$、$B=1\,\mathrm{nm^2/s}$，從零成長3600s得厚度約28.1nm。這些值只用來練公式，不對應實際乾氧或濕氧設備recipe。

追加時間應從既有厚度出發，不能每次重新用裸矽公式再直接相加厚度。後段速率較慢，表示相同時間增厚量隨起始層改變。程式以穩定二次式避免很短時間時的相消，並用方程回代檢查。

## 讀圖、練習與解析

<figure class="fb-figure"><a href="assets/figures/17.svg" target="_blank" rel="noopener" aria-label="放大Deal–Grove：薄時線性、厚時擴散限制"><img src="assets/figures/17.svg" alt="氧化厚度隨時間增加但速率下降，既有氧化層也會影響追加成長。" loading="lazy"></a><figcaption>線性速率每秒0.01奈米、拋物常數每秒1平方奈米均為教學參數，不是設備recipe。</figcaption></figure>

<div class="fb-task"><strong>讀圖任務</strong><p>「Deal–Grove成長式與線性拋物區」：由曲線斜率比較初期與後期；說明超薄介面不應無條件套此模型。再檢查：兩次各30分鐘氧化的厚度，能把兩次裸矽成長厚度直接相加嗎？</p></div>

**練習：**兩次各30分鐘氧化的厚度，能把兩次裸矽成長厚度直接相加嗎？

<details><summary>展開解析</summary>

不能。第二次有既有氧化層，傳輸阻力不同；在同模型條件下應延續原厚度或總等效時間。

</details>

## 選讀：可重算的模型

完整解壓程式包，在 `examples` 執行 `python run_models.py oxide`。這是明列條件的解析估計或合成資料；不是設備recipe、實際晶圓量測或製程TCAD。核心讀圖與練習不需程式。

## 參考與模型範圍

[相關官方課綱、原理或方法](https://www2.eecs.berkeley.edu/Courses/EE143/)；查核2026-12-01。經典原理、文件出版年與近期結構分開記錄於[來源與驗證](#080-sources)。圖與教材為原創整理，剖面未按尺寸比例；數值若未標為觀測，均是教學假設。
