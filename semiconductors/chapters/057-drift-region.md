# 功率漂移區：耐壓與導通代價

高反偏需分散電場，低摻雜厚區卻增加單極導通電阻。

## 一維單邊漂移區估計

在理想均勻摻雜、三角電場與臨界場近似下：

$$
V_B\approx\frac12E_{crit}W,\qquad
N_D\approx\frac{\epsilon_sE_{crit}}{qW},\qquad
R_{on,sp}\approx\frac{W}{q\mu_nN_D}
=\frac{4V_B^2}{\epsilon_s\mu_nE_{crit}^3}.
$$

$R_{on,sp}$是漂移區比導通電阻，單位$\mathrm{\Omega m^2}$。它不包含通道、接觸、JFET區、基板與封裝；$E_{crit}$也不是所有濃度與結構下固定不變的保證值。

## 讀出取捨

同一材料與此模型參數不變，耐壓提高兩倍，漂移區比導通電阻約四倍。高臨界場材料可能大幅改善這項取捨，因此寬能隙材料有吸引力；但遷移率、介面、成本、熱路徑與封裝仍重要。

超接面透過相反電荷區域重新分布電場，雙極元件透過少數注入進行導電調變，兩者都不應被上述單極均勻式當成矛盾或錯誤。先辨認結構，再選相應理論。

本課圖示是物理尺度分析，不是用此一式就能選定實際高壓器件或保證其工作區。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/43.svg" target="_blank" rel="noopener" aria-label="放大功率元件的耐壓與導通電阻取捨"><img src="assets/figures/43.svg" alt="低摻雜厚漂移區承受高反偏，但導通路徑變長且載子較少。" loading="lazy"></a><figcaption>單極一維漂移區近似；超接面和雙極注入會改變取捨。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「功率漂移區：耐壓與導通代價」：沿電場面積估耐壓，再用導電率解釋漂移區電阻。接著回答：耐壓提高兩倍，是否所有功率元件Ron都必定四倍？</p></div>

**練習：**耐壓提高兩倍，是否所有功率元件Ron都必定四倍？

<details><summary>展開解析</summary>

只有相同材料參數、均勻一維單極漂移區模型才有此比例；超接面、雙極注入和其他電阻分量會改變結果。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
