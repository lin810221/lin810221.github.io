# 態密度與載子濃度積分

可用的座位乘被佔據的機率，再積分才得到載子數。

## 能態與佔據分別處理

三維拋物線導帶的態密度在帶邊以上大致按能量差平方根增加；態密度不是機率，也不是載子濃度。

$$
n=\int_{E_C}^{\infty}g_C(E)f(E)\,dE,\qquad
p=\int_{-\infty}^{E_V}g_V(E)[1-f(E)]\,dE.
$$

$g_C,g_V$是每體積每能量的態密度，$f$是電子佔據機率。電洞使用未佔據機率。若態密度使用每電子伏特，積分也必須對電子伏特；不能混進焦耳微分。

## 有效態密度是積分後的簡化

非簡併、拋物線與熱平衡近似下：

$$
n=N_C e^{-(E_C-E_F)/(k_BT)},\qquad
p=N_V e^{-(E_F-E_V)/(k_BT)}.
$$

$N_C,N_V$是有效態密度，已含質量、溫度與能谷簡併。以教學$N_C=2.8\times10^{19}\,\mathrm{cm^{-3}}$、$E_C-E_F=0.2\,\mathrm{eV}$且300K計算，電子濃度約$1.22\times10^{16}\,\mathrm{cm^{-3}}$。

當費米能階接近或進入能帶，低佔據近似失效，應回到費米積分。二維量子井的態密度型態不同，一維與零維也不同；不可把三維體公式直接乘任意厚度就當成完整量子模型。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/07.svg" target="_blank" rel="noopener" aria-label="放大可用能態不等於被佔據能態"><img src="assets/figures/07.svg" alt="態密度隨導帶邊以上能量平方根增加，佔據機率下降，兩者乘積才是載子分布。" loading="lazy"></a><figcaption>態密度與機率各自規一化，不能直接當成絕對濃度。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「態密度與載子濃度積分」：先讀兩條線的不同單位，再解釋為何要對能量積分。接著回答：如果態密度不變，但把電子佔據機率全提高一倍，濃度一定提高一倍嗎？</p></div>

**練習：**如果態密度不變，但把電子佔據機率全提高一倍，濃度一定提高一倍嗎？

<details><summary>展開解析</summary>

只有所有相關能量上機率均可乘二且仍不超過一時，積分才線性加倍；實際改變EF會重新分配不同能量的佔據，不能任意逐點翻倍。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
