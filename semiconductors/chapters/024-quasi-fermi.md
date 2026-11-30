# 準費米能階與非平衡注入

一條平衡費米線不再足夠時，分別追蹤兩種載子的統計勢。

## 兩種載子的統計參數

局部非簡併分布可寫：

$$
n=n_i e^{(F_n-E_i)/(k_BT)},\qquad
p=n_i e^{(E_i-F_p)/(k_BT)},\qquad
np=n_i^2e^{(F_n-F_p)/(k_BT)}.
$$

$F_n,F_p$是電子與電洞準費米能階。熱平衡時兩者相同；光照、注入或偏壓可使其分離。當$np>n_i^2$，淨復合通常朝消除過剩載子的方向。

## 分離與梯度代表不同事情

同材質、等溫、局部漂移擴散近似下，準費米能階的空間梯度與各載子電流相關；兩條能階之間的差則表示電子電洞相對非平衡程度。可以有準費米分離但局部梯度為零，例如均勻照光並由生成復合平衡。

300K時若$F_n-F_p=0.12\,\mathrm{eV}$，$np/n_i^2\approx104$。不能立刻把$0.12\,\mathrm{eV}$當成任意接點的$0.12\,\mathrm V$量測；端點選擇、選擇性接觸與邊界都重要。

太陽電池的可用電壓與準費米分離有關，但還受接觸和損失限制；一般非平衡圖也不能只畫兩條任意線就視為解出完整元件。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener" aria-label="放大準費米能階分離表示非平衡"><img src="assets/figures/18.svg" alt="導帶價帶間有電子與電洞兩個準費米能階，分離量與np偏離平衡相關。" loading="lazy"></a><figcaption>圖為均勻區；真實元件的準費米梯度還決定電流。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「準費米能階與非平衡注入」：比較平衡共用EF與非平衡兩條準費米線，勿把線的分離直接當端電壓。接著回答：兩條準費米線水平但分開，是否必然有電流？</p></div>

**練習：**兩條準費米線水平但分開，是否必然有電流？

<details><summary>展開解析</summary>

不必然。在均勻局部模型中水平代表各自梯度為零，可對應無局部電流但生成與復合平衡的非平衡狀態。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
