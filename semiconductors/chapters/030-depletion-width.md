# 空乏近似、電荷平衡與寬度

濃度較低的一側需要更寬，才能提供相等的固定電荷。

## 分段固定電荷

突變接面以接面為零，p在左、n在右。空乏近似忽略區內可動載子，兩側遠端電場為零，因此：

$$
N_Ax_p=N_Dx_n,\qquad W=x_p+x_n,
$$
$$
W=\sqrt{\frac{2\epsilon_s(V_{bi}-V_A)}q\left(\frac1{N_A}+\frac1{N_D}\right)},\quad
x_p=\frac{N_D}{N_A+N_D}W.
$$

$V_A$定義為p端相對n端的外加正向電壓；反偏為負。需剩餘障壁為正、未崩潰且仍有準中性區。正偏接近內建障壁時，空乏近似和低注入都要重新檢查。

## 不要把寬度平均分

前節教學參數在零偏壓時$W\approx0.332\,\mathrm{\mu m}$，$x_p\approx0.302\,\mathrm{\mu m}$、$x_n\approx0.0302\,\mathrm{\mu m}$。兩邊寬度相差十倍，固定電荷總量卻相等。

單邊接面可近似總寬度落在低摻雜側，但高摻雜側不是完全沒有空乏。真實載子在空乏邊界平滑轉變，數值Poisson專題會顯示分段近似與平滑解的差異；這個差異是近似限制，不一定是求解錯誤。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/23.svg" target="_blank" rel="noopener" aria-label="放大由矩形電荷到三角電場與電位差"><img src="assets/figures/23.svg" alt="電場在空乏邊界為零，界面為最負，負電場面積的相反數是正內建電位。" loading="lazy"></a><figcaption>p在左、n在右，E指向左；電位由p往n上升。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「空乏近似、電荷平衡與寬度」：由每段斜率回推電荷符號，再檢查電位差的面積。接著回答：NA比ND小一百倍，哪邊空乏較寬？寬度比多少？</p></div>

**練習：**NA比ND小一百倍，哪邊空乏較寬？寬度比多少？

<details><summary>展開解析</summary>

p側較寬，$x_p/x_n=N_D/N_A=100$；這是固定電荷面積平衡，不是把濃度較高側畫得更寬。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
