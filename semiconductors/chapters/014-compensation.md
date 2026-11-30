# 電中性方程與補償摻雜

兩種雜質並存時，淨摻雜決定平衡載子，總雜質仍影響散射。

## 同時解兩個條件

令$D=N_D-N_A$，在完全游離、熱平衡與非簡併條件下：

$$
n-p=D,\qquad np=n_i^2,\qquad
n=\frac{D+\sqrt{D^2+4n_i^2}}2.
$$

$D$可正可負，$n,p$永遠為正。若$D$接近零，不能再用多數近似；若$D<0$且絕對值很大，直接使用上式會產生浮點相消。數值工具先穩定求多數，再用質量作用求少數。

$$
n=\frac{2n_i^2}{|D|+\sqrt{D^2+4n_i^2}}\quad(D<0).
$$

## 淨濃度不等於所有物性

例：施體$10^{17}$、受體$9\times10^{16}\,\mathrm{cm^{-3}}$，淨n型濃度約$10^{16}\,\mathrm{cm^{-3}}$。它與只摻$10^{16}$施體的材料有相近平衡多數濃度，總游離雜質卻高得多，遷移率和缺陷相關性質不必相同。

若施受體都很高但幾乎完全補償，不可只憑小淨濃度就保證材料是低雜質、低缺陷或高遷移率。化學摻雜、活化濃度、淨電荷與電性量測各有自己的意義。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/11.svg" target="_blank" rel="noopener" aria-label="放大電中性與質量作用定律一起求解"><img src="assets/figures/11.svg" alt="橫軸淨摻雜相對本質濃度，電子和電洞從對稱本質狀態平滑轉換。" loading="lazy"></a><figcaption>載子乘積關係只對本模型熱平衡成立；非平衡改用準費米能階。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「電中性方程與補償摻雜」：在零淨摻雜讀出兩者相等，再檢查多數增加時少數下降。接著回答：施體與受體完全相等時，能說材料等同高純度本質矽嗎？</p></div>

**練習：**施體與受體完全相等時，能說材料等同高純度本質矽嗎？

<details><summary>展開解析</summary>

載子電中性模型給$n=p=n_i$，但雜質與散射、缺陷仍存在，不能推論與高純度材料具有相同遷移率和壽命。

</details>

## 選讀：可重算的模型

完整解壓程式包後，在 `examples` 執行 `python run_models.py statistics`。數值使用SI，與瀏覽器標示的厘米或微米單位分開。主線讀圖和手算不要求寫程式。

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
