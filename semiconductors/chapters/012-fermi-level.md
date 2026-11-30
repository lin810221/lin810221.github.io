# 費米能階、平衡與濃度倍率

在平衡同材質中，能帶相對費米能階的位置決定載子濃度。

## 濃度與費米位置

$$
n=n_i e^{(E_F-E_i)/(k_BT)},\qquad
p=n_i e^{(E_i-E_F)/(k_BT)}.
$$

$E_i$是同一參數模型的本質能階，不必剛好位於能隙正中。態密度不對稱會造成偏移。若$n/n_i=10^6$，300K時$E_F-E_i=k_BT\ln10^6\approx0.357\,\mathrm{eV}$。

在熱平衡、連通且同溫的元件中，費米能階應一致；導帶與價帶可以彎曲。若畫出平衡能帶卻讓費米線在空間傾斜，通常混淆了熱平衡與帶電流的狀態。

## 每十倍濃度對應約60mV

$$
\Delta\psi=V_T\ln\frac{n_2}{n_1},\qquad V_T=\frac{k_BT}{q}.
$$

同材質、平衡Boltzmann近似下，電子濃度差十倍對應電位差約$59.5\,\mathrm{mV}$，300K成立。這個「60mV」來自熱統計，不是固定晶片電壓規格，也不是任何新型電晶體都必須服從的唯一開關限制。

量測端電壓需考慮接觸與整個電路的電化學勢。平衡PN接面的內建電位不能當成一顆能無限供電的電池；在閉合回路中接觸勢與平衡條件必須一起計入。

## 讀圖、練習與解析

<figure class="sc-figure"><a href="assets/figures/09.svg" target="_blank" rel="noopener" aria-label="放大本質濃度對溫度與參數敏感"><img src="assets/figures/09.svg" alt="以300K一百億每立方厘米規一化的教學模型，顯示溫度對本質濃度的指數影響。" loading="lazy"></a><figcaption>此處固定Eg作趨勢示範；精確變溫還需Eg(T)與一致態密度參數。</figcaption></figure>

<div class="sc-task"><strong>讀圖任務</strong><p>「費米能階、平衡與濃度倍率」：比較線性溫度與對數濃度，指出變溫時不能保持ni不變。接著回答：300K平衡時同材質兩點電子濃度差一百倍，電位差多少？</p></div>

**練習：**300K平衡時同材質兩點電子濃度差一百倍，電位差多少？

<details><summary>展開解析</summary>

$\Delta\psi=V_T\ln100\approx0.119\,\mathrm V$，電子較多處電位較高、導帶較低；仍需Boltzmann近似與共同EF。

</details>

## 參考與適用條件

[相關原理與官方資料](https://www.chu.berkeley.edu/modern-semiconductor-devices-for-integrated-circuits-chenming-calvin-hu-2010/)；查核2026-11-30。經典理論、原教材出版年、軟體版本與近期元件進展分別記錄於[來源與版本](#072-sources)。本節原創推導、圖解與教學參數依上文條件使用；未標為量測的數值均非製程保證值。
