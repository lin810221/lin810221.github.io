# Guard band與條件通過機率

縮小測試接受窗口可減少某些誤放，也可能增加良品誤殺。

## 先定義真值、偏差和噪聲

假設量測$M=x+b+\varepsilon$，$x$是真值，$b$是固定偏差，誤差$\varepsilon$服從均值零、標準差$\sigma>0$的常態。規格下上限為$L,U$，guard為$g\ge0$且接受窗口不空：

$$
P(pass\mid x)=\Phi\!\left(\frac{U-g-x-b}{\sigma}\right)
-\Phi\!\left(\frac{L+g-x-b}{\sigma}\right).
$$

$\Phi$是標準常態累積分布。假設規格0.95至1.05伏、噪聲標準差10毫伏，真值0.94伏仍可能量到規格內；內縮10毫伏會降低其通過機率，同時也降低靠近規格邊界良品的通過率。這是假設量測模型，不是已量測產品分布。

## 窗口要按品質目標設計

條件機率只回答某真值會如何被測試，出貨不良比例還需真值分布和誤差模型。量測偏差也可能隨site、溫度或時間改變，不宜只靠對稱縮窗掩蓋。若量測本身不穩定，先改善量測通常比盲目加大guard更有資訊。

選讀互動可改真值、噪聲和guard，觀察兩種代價。工程決策需把品質目標、量測能力、誤殺成本和漏失後果一起列出，沒有一個對所有產品都最佳的固定guard。

## 圖解練習與解析

<figure class="pk-figure"><a href="assets/figures/46.svg" target="_blank" rel="noopener" aria-label="放大Guard band在誤放與誤殺之間取捨"><img src="assets/figures/46.svg" alt="不同測試窗口下的條件通過率隨真值變化，規格外仍可能通過。" loading="lazy"></a><figcaption>只是假設常態量測誤差；不是已量測的GRR或產品出貨缺陷率。</figcaption></figure>

<div class="pk-task"><strong>讀圖任務</strong><p>「Guard band與條件通過機率」：選一個規格外與一個規格內真值，比較縮窗後的通過率。再用本節條件回答：Guard越大，是不是品質指標必定全面變好且沒有代價？</p></div>

**練習：**Guard越大，是不是品質指標必定全面變好且沒有代價？

<details><summary>展開解析</summary>

不是。可能降低不良通過，也增加良品誤殺；出貨不良比例還受分母和真值分布影響。

</details>

## 選讀計算

完整解壓程式包，在 `examples` 執行 `python run_models.py guardband`。模型使用明列的假設參數，核心閱讀不需程式；這不是實機、封裝製造或資格驗證。

## 來源與適用範圍

[官方原理、平台或分析方法](https://www.teradyne.com/test-cell-solutions/)。查核2026-12-01；出版、規範修訂與當日查核分開記錄於[來源與驗證](#088-sources)。剖面非比例，未標為實測的數值皆是教學假設。
