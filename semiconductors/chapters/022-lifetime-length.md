# 少數載子壽命與擴散長度

時間尺度與空間尺度透過擴散方程相連，但不能混為同一量。

## 均勻低注入的時間衰減

$$
\frac{d\Delta n}{dt}=-\frac{\Delta n}{\tau_n},\qquad
\Delta n(t)=\Delta n(0)e^{-t/\tau_n}.
$$

$\Delta n$是相對平衡的過剩少數載子，$\tau_n$是此條件下的有效壽命。假設空間均勻、生成已關閉且壽命不隨注入改變。經過一個壽命留下約36.8%，不是全部消失。

## 半無限穩態的空間衰減

$$
D_n\frac{d^2\Delta n}{dx^2}-\frac{\Delta n}{\tau_n}=0,\qquad
L_n=\sqrt{D_n\tau_n},\qquad
\Delta n(x)=\Delta n(0)e^{-x/L_n}.
$$

需要遠端過剩濃度趨零與一維、均勻、無顯著漂移等條件。$D_n=0.003\,\mathrm{m^2/s}$、$\tau_n=1\,\mathrm{\mu s}$得到$L_n\approx54.8\,\mathrm{\mu m}$。這是分布尺度，不是每個電子都走同一距離後突然復合。

薄基極、有限長接觸與表面復合會改變邊界，因此空間解不一定是單一指數。量測衰減也可能混合體復合、表面與擴散；若直接用一個指數擬合，應明說那是有效壽命，而不是唯一缺陷常數。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/17.svg" target="_blank" rel="noopener" aria-label="放大壽命與擴散長度"><img src="assets/figures/17.svg" alt="時間衰減與空間衰減分開規一化，兩條指數相同外觀但座標代表不同物理量。" loading="lazy"></a><figcaption>時間為均勻低注入衰減；空間為半無限穩態一維擴散。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「少數載子壽命與擴散長度」：先讀軸再求衰減至初值約37%的時間或距離。接著回答：壽命增加四倍而擴散係數不變，擴散長度增加多少？</p></div>

**練習：**壽命增加四倍而擴散係數不變，擴散長度增加多少？

<details><summary>展開解析</summary>

$L=\sqrt{D\tau}$，因此增加兩倍；不是四倍。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py recombination`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/pages/lecture-notes/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
